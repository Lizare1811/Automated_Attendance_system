#Attendance system

import cv2

# Load face detector and trained recognizer
face = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
rec = cv2.face.LBPHFaceRecognizer_create()
rec.read("trainer.yml")

cam = cv2.VideoCapture(0)
font = cv2.FONT_HERSHEY_SIMPLEX

marked = False

while True:
    ret, img = cam.read()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        roi_gray = gray[y:y+h, x:x+w]
        id_, conf = rec.predict(roi_gray)

        if conf < 70:
            text = "AUTHORIZED"
            if not marked:
                print("✅ Person Present (AUTHORIZED)")
                marked = True
        else:
            text = "NOT IN LIST"
            if not marked:
                print("❌ Person not in the list")
                marked = True

        # Show correct text on camera
        cv2.putText(img, text, (x, y-10), font, 1, (0,255,0) if conf<70 else (0,0,255), 2)
        cv2.rectangle(img, (x, y), (x+w, y+h), (255,0,0), 2)

    cv2.imshow("Attendance Recognition", img)

    if cv2.waitKey(1) == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
