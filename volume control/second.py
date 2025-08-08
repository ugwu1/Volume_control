import cv2

face = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
img = cv2.VideoCapture(0)

while True:
    _,webcan = img.read()
    gray = cv2.cvtColor(webcan, cv2.COLOR_BGR2GRAY)
    size = face_cascade.detectMultiScale(gray, 3.5, 4)

    for (x, y,w, z) in face:
        cv2.rectangle(webcan,(x,y), (x+w, y+z), 2.3, 5)
    cv2.imshow("face",webcan)

    key = cv2.waitKey(1)
    if key == 27:
        break

img.release()
cv2.destroyAllWindows()





