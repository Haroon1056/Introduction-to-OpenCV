# Task 6: Edge Detection and Contour Analysis
# Instructions for the Intern:
# Create a new script called edges_and_contours.py that:
# 1. Loads an image named sample.jpg.
# 2. Converts it to grayscale.
# 3. Applies a binary threshold and shows the result.
# 4. Applies Canny edge detection and saves it as edges.jpg.
# 5. Finds contours from the edge image.
# 6. Draws all contours in green on the original image.
# 7. Saves the final image as contours.jpg.
# Bonus Task:
# ● Print the number of contours found on the terminal.
# ● Try changing thresholds to see how it affects results.

import cv2

# 1. Loads an image named sample.jpg.
img = cv2.imread("images/sample.jpeg")

# 2. Converts it to grayscale.
gry = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 3. Applies a binary threshold and shows the result.
_, thresh = cv2.threshold(gry, 127, 255, cv2.THRESH_BINARY)

# 4. Applies Canny edge detection and saves it as edges.jpg.
edges = cv2.Canny(thresh, 150, 300)
cv2.imwrite("output_images/edges.jpg", edges) 

# 5. Finds contours from the edge image.
contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
print(f"Number of contours found: {len(contours)}")

# 6. Draws all contours in green on the original image.
cv2.drawContours(img, contours, -1, (0, 255, 0), 3)

# 7. Saves the final image as contours.jpg.
cv2.imwrite("output_images/contours.jpg", img)

cv2.imshow("Original Image", img)
cv2.imshow("Thresholded Image", thresh)
cv2.imshow("Canny Edges", edges)
cv2.imshow("Contours", img)
cv2.waitKey(0)
cv2.destroyAllWindows()