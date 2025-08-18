# Task 7: Real-Time Object Tracker
# Instructions for the Intern:
# 1. Create a script called color_tracker.py.
# 2. Use webcam feed to detect a colored object (red or blue).
# 3. Show three windows:
# ○ Original video
# ○ Mask (black/white)
# ○ Detected object (color-preserved region)
# 4. Allow quitting with the q key.
# Bonus: 
# Try drawing a bounding rectangle or circle around the detected region using cv2.findContours().




import cv2

cap = cv2.VideoCapture(0)

# HSV range for red color
lower_red = (0, 120, 70)
upper_red = (10, 255, 255)

# HSV range for blue color
lower_blue = (100, 150, 0)
upper_blue = (140, 255, 255)

while True:
    ret, frame = cap.read()
    if ret == True:
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask_blue = cv2.inRange(hsv, lower_blue, upper_blue)
        mask_red = cv2.inRange(hsv, lower_red, upper_red)
        mask = cv2.bitwise_or(mask_blue, mask_red)
        result = cv2.bitwise_and(frame, frame, mask=mask)
        
            
        cv2.imshow("Original video", frame)
        cv2.imshow("Mask", mask)
        cv2.imshow("Detected object", result)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    else:
        break

cap.release()
cv2.destroyAllWindows()