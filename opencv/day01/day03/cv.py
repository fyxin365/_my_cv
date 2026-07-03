import cv2
import numpy as np

img = cv2.imread("D:\\robot.png")
if img is None:
    print("未找到图片")
    exit()
gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray,(3,3),sigmaX=0)
canny = cv2.Canny(blur,50,150)
cv2.rectangle(img,(50, 50), (200, 200), (0, 255, 0), 2)
cv2.circle(img,((img.shape[1])//2,(img.shape[0])//2),300,(255,0,0),3)
cv2.putText(img,"yuanshen",(50, 300),2,2,(0,0,255),2)


cv2.imshow("gray",gray)
cv2.imshow('img',img)
cv2.imshow('canny',canny)

cv2.waitKey(0)
cv2.destroyAllWindows()