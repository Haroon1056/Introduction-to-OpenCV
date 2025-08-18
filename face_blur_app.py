import cv2

face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if ret == True:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
        
        for (x, y, w, h) in faces:
            # Extract the face region
            face_roi = frame[y:y+h, x:x+w]
            # Apply Gaussian blur
            blurred_face = cv2.GaussianBlur(face_roi, (51, 51), 30)
            # Replace original with blurred face
            frame[y:y+h, x:x+w] = blurred_face
            # Draw rectangle around the face
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        # Add text label
        cv2.putText(frame, "Press Q to Quit", (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

        
        cv2.imshow("Face Blur", frame)
        if cv2.waitKey(1) & 0xff == ord('q'):
            cv2.imwrite("output_images/blurred_face.jpg", frame)
            break
    else:
        break
    
cap.release()
cv2.destroyAllWindows()