import cv2
from ultralytics import YOLO
model = YOLO("D:\\yolo-Weight\\yolov8n.pt")
cap = cv2.VideoCapture(0)
while cap.isOpened():
    ret,frame = cap.read()
    if ret == True:
        results = model(frame)
        img_show = results[0].plot()

        cv2.imshow('frame',img_show)
    k = cv2.waitKey(25)
    if k & 0XFF == ord('q'):
        break
    else:
        break
cap.release()
cv2.destroyAllWindows()