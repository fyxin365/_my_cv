import cv2
import numpy as np

def recognize_digit(armor_roi, templates):
    best_score = -1
    best_digit = None

    # 遍历所有模板数字
    for digit, tmpl in templates.items():
        # 修复：把模板缩放到 和 ROI 一样宽、一样高
        h, w = armor_roi.shape[:2]
        tmpl_resized = cv2.resize(tmpl, (w, h))
        
        # 模板匹配
        result = cv2.matchTemplate(armor_roi, tmpl_resized, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, _ = cv2.minMaxLoc(result)
        
        # 记录最高分
        if max_val > best_score:
            best_score = max_val
            best_digit = digit

    return best_digit, best_score

def main():
    # 1. 加载数字模板 1~8
    templates = {}
    for i in range(1, 9):
        tmpl = cv2.imread(f"templates/{i}.png", 0)
        if tmpl is not None:
            templates[str(i)] = tmpl

    # 2. 读取要识别的图片
    test_img = cv2.imread(r"D:\num.png", 0)
    if test_img is None:
        print("无测试图片！")
        return

    # 3. 二值化（让数字更清晰，匹配更准）
    _, test_bin = cv2.threshold(test_img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    # 4. 数字识别
    digit, score = recognize_digit(test_bin, templates)
    print(f"识别结果：{digit}，置信度：{score:.2f}")

    # 显示图片
    cv2.imshow("test", test_img)
    cv2.imshow("binary", test_bin)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()