# Task 2: Image Read/Write Practice

# Instructions for the Intern:
# 1. Download any image and save it in your project folder as sample.jpg.
# 2. Write a Python script (image_io.py) to do the following:
# ○ Load the image.
# ○ Display it in a window with the title "Original Image".
# ○ Save a copy with the name copy_sample.jpg.
# 3. Then modify the script to:
# ○ Convert the image to grayscale using cv2.cvtColor()
# ○ Save the grayscale image as gray_sample.jpg
# gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
# cv2.imwrite('gray_sample.jpg', gray)

import cv2

# Load the image
img = cv2.imread("images\sample.jpeg")

if img is None:
    print("Image not Found.")
else:
    print("Image Loaded Successfully.")

# Display it in a window with the title "Original Image"
cv2.imshow("Original Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Save a copy with the name copy_sample.jpg
cv2.imwrite("output_images\copy_sample.jpg", img)

# Convert the image to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imwrite("output_images\gray_sample.jpg", gray)