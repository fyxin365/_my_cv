import cv2
import numpy as np

def find_blue():
    cap = cv2.VideoCapture(0)
    # blue_min = np.array([70,130,90])
    # blue_max = np.array([130,255,255])
    red1_min = np.array([0,130,120])
    red1_max = np.array([10,255,255])
    red2_min = np.array([160,130,120])
    red2_max = np.array([179,255,255])
    while True:
        ret,frame = cap.read()
        if not ret:
            print("未检测到设备")
            break
        hsv_img = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
        mask1 = cv2.inRange(hsv_img,red1_min,red1_max)
        mask2 = cv2.inRange(hsv_img,red2_min,red2_max)
        mask = cv2.bitwise_or(mask1,mask2)
        mask = cv2.GaussianBlur(mask,(3,3),sigmaX=0)
        kernel = np.ones((3,3),np.uint8)
        img = cv2.morphologyEx(mask,cv2.MORPH_OPEN,kernel)
        img = cv2.morphologyEx(img,cv2.MORPH_CLOSE,kernel)
        img = cv2.morphologyEx(img,cv2.MORPH_CLOSE,kernel)

        contours,_ = cv2.findContours(img,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
        for con in contours:
            area = cv2.contourArea(con)
            if area < 150:
                continue
            x, y, w, h = cv2.boundingRect(con)
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0,0,255), 2)
            cx = x + w // 2
            cy = y + h // 2
            cv2.circle(frame, (cx, cy), 4, (0, 255, 0), -1)
            cv2.putText(frame,"ysnb",(x,y),1,3,(255,0,0),3)
        cv2.imshow("img",img)
        cv2.imshow("mask",mask)
        cv2.imshow("frame",frame)
        k = cv2.waitKey(1)
        if k == ord("q"):
            break
    cv2.destroyAllWindows()
if __name__ == '__main__':
    find_blue()
    
    