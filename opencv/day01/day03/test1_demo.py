import cv2
import numpy as np

def nothing(x):
    pass

def main():
    img = cv2.imread("D:\\robot.png")
    if img is None:
        print("图片读取失败，请检查路径")
        return
    
    cv2.namedWindow("mask",cv2.WINDOW_NORMAL)
    cv2.createTrackbar('H_min','mask',0,179,nothing)
    cv2.createTrackbar('H_max','mask',179,179,nothing)
    cv2.createTrackbar('S_min','mask',0,255,nothing)
    cv2.createTrackbar('S_max','mask',255,255,nothing)
    cv2.createTrackbar('V_min','mask',0,255,nothing)
    cv2.createTrackbar('V_max','mask',255,255,nothing)

    cv2.setTrackbarPos('H_min','mask',0)
    cv2.setTrackbarPos('H_max','mask',10)
    cv2.setTrackbarPos('S_min','mask',100)
    cv2.setTrackbarPos('S_max','mask',255)
    cv2.setTrackbarPos('V_min','mask',100)
    cv2.setTrackbarPos('V_max','mask',255)

    while True:
        if cv2.getWindowProperty('mask', cv2.WND_PROP_VISIBLE) < 1:
            print("窗口已关闭，退出循环")
            break

        h_min = cv2.getTrackbarPos('H_min','mask')
        h_max = cv2.getTrackbarPos('H_max','mask')
        s_min = cv2.getTrackbarPos('S_min','mask')
        s_max = cv2.getTrackbarPos('S_max','mask')
        v_min = cv2.getTrackbarPos('V_min','mask')
        v_max = cv2.getTrackbarPos('V_max','mask')

        lower = np.array([h_min,s_min,v_min])
        upper = np.array([h_max,s_max,v_max])

        hsv = cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv,lower,upper)

        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))
        mask_closed = cv2.morphologyEx(mask,cv2.MORPH_CLOSE,kernel)
        mask_opened = cv2.morphologyEx(mask_closed,cv2.MORPH_OPEN,kernel)
        # 在mask_opened之后添加
        contours,_ = cv2.findContours(mask_opened,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
        for cnt in contours:
            area = cv2.contourArea(cnt)
            if area>300: # 过滤小噪点
                x,y,w,h = cv2.boundingRect(cnt)
                cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)
                cv2.putText(img,"4",(x,y-5),cv2.FONT_HERSHEY_SIMPLEX,0.8,(255,0,0),2)

        cv2.imshow("robot",img)
        cv2.imshow("mask",mask_opened)
        k = cv2.waitKey(1)
        if k == ord("q"):
            break
    cv2.destroyAllWindows()
if __name__ == "__main__":
    main()