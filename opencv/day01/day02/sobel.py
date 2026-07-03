import cv2
import numpy as np

img = cv2.imread("D:\\mc.png", 0)  
h, w = img.shape[:2]               
img = cv2.resize(img, (int(0.7*w), int(0.7*h)))

# Sobel
sobel_x = cv2.Sobel(img, cv2.CV_16S, 1, 0)
sobel_y = cv2.Sobel(img, cv2.CV_16S, 0, 1)
abs_x = cv2.convertScaleAbs(sobel_x)
abs_y = cv2.convertScaleAbs(sobel_y)
sobel_all = cv2.addWeighted(abs_x, 0.5, abs_y, 0.5, 0)

# Laplacian
lap = cv2.Laplacian(img, cv2.CV_16S)
lap_all = cv2.convertScaleAbs(lap)

# Canny
blur = cv2.GaussianBlur(img, (3,3), 0)
canny = cv2.Canny(blur, 20, 100)

cv2.imshow("sobel", sobel_all)
cv2.imshow("lap", lap_all)
cv2.imshow("canny", canny)
cv2.waitKey(0)
cv2.destroyAllWindows()