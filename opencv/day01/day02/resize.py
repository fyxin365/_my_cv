import cv2
import numpy as np

def mouse(event, x, y, flag, userdata):
    if event == cv2.EVENT_LBUTTONDOWN:
        print("坐标：", x, y)

# 读取原图
img = cv2.imread("D:\\load.jpg")
h, w = img.shape[:2]

# 🔥 修正：按「近左上 → 近右上 → 远右上 → 远左上」的顺序取点
# 这里用示例值，你可以用鼠标点击获取自己的路的四个角点
pst1 = np.float32([
    [200, 900],  # 路的【近】左上角（画面下方）
    [800, 900],  # 路的【近】右上角（画面下方）
    [650, 500],  # 路的【远】右上角（画面上方消失点右侧）
    [350, 500]   # 路的【远】左上角（画面上方消失点左侧）
])

# 目标：把梯形变成一个正矩形（鸟瞰图）
pst2 = np.float32([
    [0, 0],
    [400, 0],
    [400, 600],
    [0, 600]
])

# 计算透视变换矩阵
M = cv2.getPerspectiveTransform(pst1, pst2)

# 执行变换
dst = cv2.warpPerspective(img, M, (400, 600))

# 显示
cv2.imshow('img', img)
cv2.imshow('bird_view', dst)
cv2.setMouseCallback('img', mouse)

cv2.waitKey(0)
cv2.destroyAllWindows()