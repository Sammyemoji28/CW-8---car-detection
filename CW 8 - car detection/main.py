
import cv2

carDetection = cv2.CascadeClassifier("cars.xml")
video = cv2.VideoCapture("video.mp4")

while True:
    if not video.isOpened():
        break
    status, frame = video.read()
    if not status:
        break
    grayFrame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    carData = carDetection.detectMultiScale(grayFrame)
    for (x,y,w,h) in carData:
        cv2.rectangle(frame, (x,y), (x + w, y + h), (0,0,255), 5)
    cv2.imshow("car video", frame)
    key = cv2.waitKey(10)
    if key == 32:
        exit()

video.release()
cv2.destroyAllWindows