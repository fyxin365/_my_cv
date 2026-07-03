import cv2
import numpy as np

class Config:
    blue_lower = np.array([90,100,100])
    blue_upper = np.array([124,255,255])
    min_area = 220       # 150→220，过滤地面小块反光
    min_aspect_ratio = 2.2
    max_aspect_ratio = 7.5
    angle_tolerance = 18
    PAIR_MAX_DIST_RATIO = 2.0
    ANGLE_DIFF_MAX = 12

def extract_red_light_mask(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, Config.blue_lower, Config.blue_upper)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(6,6))
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    return mask

def is_light_bar(contour):
    area = cv2.contourArea(contour)
    if area < Config.min_area:
        return False, None
    rect = cv2.minAreaRect(contour)
    w, h = rect[1]
    if w < h:
        long_side = h
        short_side = w
        angle = rect[2]
    else:
        long_side = w
        short_side = h
        angle = rect[2]
    if angle > 45:
        angle -= 90
    aspect_ratio = long_side / max(short_side, 1e-5)
    if not (Config.min_aspect_ratio < aspect_ratio < Config.max_aspect_ratio):
        return False, None
    if abs(angle) > Config.angle_tolerance:
        return False, None
    return True, (rect[0], (long_side, short_side), angle, aspect_ratio)

def pair_light_bars(light_bars):
    pairs = []
    n = len(light_bars)
    if n < 2:
        return pairs
    for i in range(n):
        for j in range(i + 1, n):
            center_i, (long_i, short_i), angle_i, _ = light_bars[i]
            center_j, (long_j, short_j), angle_j, _ = light_bars[j]
            dist = np.linalg.norm(np.array(center_i) - np.array(center_j))
            avg_length = (long_i + long_j) / 2.0
            if dist > Config.PAIR_MAX_DIST_RATIO * avg_length:
                continue
            if abs(angle_i - angle_j) > Config.ANGLE_DIFF_MAX:
                continue
            pairs.append((light_bars[i], light_bars[j]))
    return pairs

def main():
    # 改成相对路径，图片放代码同目录
    img = cv2.imread("D:\\robot.png")
    print("读取图片结果：", img is not None)
    if img is None:
        print("【错误】找不到robot.png！把图片放到代码同一个文件夹")
        return

    mask = extract_red_light_mask(img)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    light_bars = []
    for cnt in contours:
        ok, info = is_light_bar(cnt)
        if ok:
            light_bars.append(info)

    pairs = pair_light_bars(light_bars)
    print(f"检测到 {len(light_bars)} 个灯条，配对 {len(pairs)} 组装甲板")

    vis = img.copy()
    for cnt in contours:
        ok, _ = is_light_bar(cnt)
        if ok:
            rect = cv2.minAreaRect(cnt)
            box = cv2.boxPoints(rect)
            box = np.int32(box)
            cv2.drawContours(vis, [box], 0, (0, 255, 0), 2)

    for bar1, bar2 in pairs:
        c1 = tuple(np.int32(bar1[0]))
        c2 = tuple(np.int32(bar2[0]))
        cv2.line(vis, c1, c2, (255, 0, 0), 2)

    # 固定弹窗位置，防止跑丢
    cv2.namedWindow('result', cv2.WINDOW_NORMAL)
    cv2.moveWindow('result', 50, 50)
    cv2.imshow('result', vis)

    cv2.namedWindow('mask', cv2.WINDOW_NORMAL)
    cv2.moveWindow('mask', 50, 450)
    cv2.imshow('mask', mask)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == '__main__':
    main()