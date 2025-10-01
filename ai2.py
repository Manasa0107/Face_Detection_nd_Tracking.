import cv2
import os
dataset="dataset"
name="champ"
path=os.path.join(dataset,name)
if not os.path.isdir(path):
    os.makedirs(path)

(width,height)=(130,100)    
    
alg = "haarcascade_frontalface_alt.xml"  # Ensure this XML is in your folder
haar_cascade = cv2.CascadeClassifier(alg)
cam = cv2.VideoCapture(0)  # Use 0 for default camera
count=1
while count<31:
    ret, img = cam.read()
    if not ret:  # If frame not read, stop program
        break
    grayImg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    face = haar_cascade.detectMultiScale(grayImg, 1.3, 4)
    for (x, y, w, h) in face:
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
        faceonly=grayImg[y:y+h,x:x+w]
        resizeImg=cv2.resize(faceonly,(width,height))
        cv2.imwrite("%s/%s.jpg"%(path,count),resizeImg)
        count+=1
    cv2.imshow('FaceDetection', img)
    key = cv2.waitKey(10)
    if key == 27:
        break
print("image capyures")

cam.release()
cv2.destroyAllWindows()
