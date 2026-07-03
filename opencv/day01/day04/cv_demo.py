import cv2
import numpy as np

# ========== 可修改参数 ==========
IMAGE_PATH = "D:\\bf.jpg"    # 替换为你的图片路径
KERNEL_SIZE = 3            # 卷积核大小，数值越大效果越强
ITER_TIMES = 1             # 迭代次数，次数越多效果越强


def main():
    # 1. 读取图片
    img = cv2.imread(IMAGE_PATH)
    if img is None:
        print("图片读取失败，请检查文件路径")
        return

    # 2. 转灰度图，再做二值化（形态学操作一般针对二值图使用）
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # 阈值127：大于127变白，小于变黑，可根据自己的图片亮度调整
    _, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

    # 3. 创建矩形卷积核（形态学操作的“模板”）
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (KERNEL_SIZE, KERNEL_SIZE))

    # 4. 腐蚀操作：白色区域收缩，去除小噪点
    img_erode = cv2.erode(binary, kernel, iterations=ITER_TIMES)

    # 5. 膨胀操作：白色区域扩张，填补缺口
    img_dilate = cv2.dilate(binary, kernel, iterations=ITER_TIMES)

    # 6. 三张图横向拼接，方便对比
    # 单通道转三通道，方便统一加文字标注
    binary_show = cv2.cvtColor(binary, cv2.COLOR_GRAY2BGR)
    erode_show = cv2.cvtColor(img_erode, cv2.COLOR_GRAY2BGR)
    dilate_show = cv2.cvtColor(img_dilate, cv2.COLOR_GRAY2BGR)

    # 每张图加标题文字
    cv2.putText(binary_show, "Original 原图", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
    cv2.putText(erode_show, "Eroded 腐蚀", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
    cv2.putText(dilate_show, "Dilated 膨胀", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

    result = np.hstack([binary_show, erode_show, dilate_show])

    # 7. 显示窗口，按任意键关闭
    cv2.imshow("形态学操作对比", result)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()