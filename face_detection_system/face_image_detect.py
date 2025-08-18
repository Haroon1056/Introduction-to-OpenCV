import cv2

img = cv2.imread("sample.jpeg")
img = cv2.resize(img, (600, 400))
gry = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

face_casecade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

face = face_casecade.detectMultiScale(gry, scaleFactor=1.1, minNeighbors=3)

for (x, y, w, h) in face:
    cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)

cv2.putText(img, f"Faces: {len(face)}", (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)

cv2.imshow('Image', img)
cv2.imwrite('Faces_Found.jpg', img)

cv2.waitKey(0)
cv2.destroyAllWindows()