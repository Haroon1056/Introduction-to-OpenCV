# Task 3: Image Editing Practice
# Instructions for the Intern:
# Write a Python script named image_editing.py that:
# 1. Loads sample.jpg
# 2. Resizes it to half its size and saves it as resized_sample.jpg
# 3. Rotates it 45° and saves as rotated_sample.jpg
# 4. Crops the top-left corner (first 100x100 pixels) and saves it as cropped_sample.jpg
# 5. Draws:
# ○ A rectangle around a visible object
# ○ A circle somewhere on the image
# ○ A diagonal red line
# ○ The text "Learning OpenCV" at the top
# 6. Saves the final image as edited_sample.jpg

import cv2

# 1. Loads sample.jpg
image = cv2.imread(r"images\sample.jpeg") 

if image is None:
    print("Image not Founded.")
else:
    print("Image Loaded Successfully")


# 2. Resizes it to half its size and saves it as resized_sample.jpg
scale_percent = 50 # Reduce size by 50%
width = int(image.shape[1] * scale_percent / 100)
height = int(image.shape[0] * scale_percent / 100)
resized = cv2.resize(image, (width, height))

# Save using raw string or forward slash
cv2.imwrite(r"output_images\resized_sample.jpg", resized)

# 3. Rotates it 45° and saves as rotated_sample.jpg
# Rotates it 45°
(w,h) = image.shape[0], image.shape[1]
center = (w / 2, h / 2)

matrix = cv2.getRotationMatrix2D(center, 45, 1)
rotated = cv2.warpAffine(image, matrix, (h,w))

# saves as rotated_sample.jpg
cv2.imwrite(r"output_images\rotated_sample.jpg", rotated)

# 4. Crops the top-left corner (first 100x100 pixels) and saves it as cropped_sample.jpg
# Crops the top-left corner (first 100x100 pixels)
cropped = image[0:100, 0:100]

#saves it as cropped_sample.jpg
cv2.imwrite (r"output_images\cropped_sample.jpg", cropped)

# 5. Draws:
# ○ A rectangle around a visible object
# ○ A circle somewhere on the image
# ○ A diagonal red line
# ○ The text "Learning OpenCV" at the top
# 6. Saves the final image as edited_sample.jpg

re_img = cv2.resize(image, (600,400))

# ○ A rectangle around a visible object
rect_image = cv2.rectangle(img=re_img, pt1=(250, 30), pt2=(355, 170), color=(0, 255, 0), thickness=2, lineType=cv2.LINE_AA)

# ○ A circle somewhere on the image
cir_image = cv2.circle(img=rect_image, center=(220,235), radius=55, color=(255, 0, 0), thickness=2, lineType=cv2.LINE_AA)

# ○ A diagonal red line
line_image = cv2.line(img = cir_image, pt1= (30,35), pt2= (170,35), color = (0, 0,255), thickness=2, lineType = 4)

# ○ The text "Learning OpenCV" at the top
txt_image = cv2.putText(img=line_image, text='Learning OpenCV', org=(30, 30), fontFace=1,fontScale=1, color=(0, 0, 255), thickness=2, lineType=cv2.LINE_AA)

# 6. Saves the final image as edited_sample.jpg
cv2.imwrite(r"output_images\edited_sample.jpg", txt_image)



cv2.imshow("image", image)
cv2.imshow("resized", resized)
cv2.imshow("rotated", rotated)
cv2.imshow("Cropped", cropped)
cv2.imshow("Resize Image", re_img)
cv2.imshow("Rectangle Image", txt_image)
cv2.waitKey(0)
cv2.destroyAllWindows()


