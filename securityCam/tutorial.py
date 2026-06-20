import datetime
import time
import cv2
from debugpy.common.timestamp import current

cap=cv2.VideoCapture(0)
face_cascade=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
body_cascade=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_fullybody.xml")

detection=False
timer_start=False
detection_stopped_time=None
seconds_to_record_after_detection=5

frame_size=(int(cap.get(3)),int(cap.get(4)))
fourcc=cv2.VideoWriter_fourcc("m","p","4","v") #to print the video in specific format like mp4,mkv


while True:
    ret,frame=cap.read()

    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    faces=face_cascade.detectMultiScale(gray,1.1,5)
    bodies=face_cascade.detectMultiScale(gray,1.1,5)

#to check if my face and body is inside frame or not
#if it detects the face and body it will continue but if it donot detect us it start recording for how long we haven't been recorded
    if len(faces)+len(bodies)>0:
        if detection:
            timer_start=False
        else:
            detection=True
            current_time=datetime.datetime.now().strftime("%d-%m-%Y-%H-%M-%S")
            out = cv2.VideoWriter(f"f'{current_time}.mp4", fourcc, 20, frame_size)  # videowriter("name for saving file ,format(4cc),frame rate,frame_size
            print("started recording!")
    elif detection:
        if timer_start:
            if time.time()-detection_stopped_time>seconds_to_record_after_detection:
                detection=False
                timer_start=False
                out.release()
                print("Stopped recording!")
        else:
            timer_start=True
            detection_stopped_time=time.time()

    if detection:
        out.write(frame)
#display the cam
    cv2.imshow('frame',frame)
    if cv2.waitKey(1)==ord('q'):
        break

out.release()
cap.release()
cv2.destroyAllWindows()

