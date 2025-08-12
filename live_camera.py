# Task 4: Live Camera App
# Instructions for the Intern:
# Create a script named live_camera.py to:
# 1. Access your laptop webcam.
# 2. Display the video feed in a window titled "Live Camera".
# 3. Resize the frame to 640x480.
# 4. Add the text "Press Q to Quit" on top-left corner of each frame.
# 5. When 'q' is pressed:
# ○ Stop the video feed
# ○ Save the last frame as last_frame.jpg
# ○ Close all windows
# Bonus:
# ● Try to write the video feed to webcam_output.avi using VideoWriter.


import cv2

fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter(r'output_videos\webcam_output.avi', fourcc, 20.0, (640, 480))

cap = cv2.VideoCapture(0)

while True:
    ref, frame = cap.read()
    if ref == True:
        frame = cv2.resize(frame, (640, 480))
        cv2.putText(frame, "Press Q to Quit", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                    1, (0, 255, 0), 2, cv2.LINE_AA)
        out.write(frame)
        cv2.imshow("Live Camera", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            cv2.imwrite("output_images\last_frame.jpg", frame)
            break
    else:
        break

cap.release()
out.release()