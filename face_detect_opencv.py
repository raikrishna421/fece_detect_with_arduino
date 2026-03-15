import cv2
import serial

ser = serial.Serial('COM5',9600)

face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
cap = cv2.VideoCapture(0)

while True:
   ret, frame = cap.read()
   gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
   faces = face_cascade.detectMultiScale(gray,1.3,5)

   for (x,y,w,h) in faces:
       center_x = x + w//2
      
       if center_x < 200:
           ser.write(b'L')
       elif center_x > 400:
           ser.write(b'R')
       else:
           ser.write(b'F')

   cv2.imshow("Frame",frame)
   if cv2.waitKey(1)==27:
       break