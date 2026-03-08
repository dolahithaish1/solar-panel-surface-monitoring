import cv2
import numpy as np

# Load image
image = cv2.imread('solar_panel.jpg')

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Blur image to reduce noise
blur = cv2.GaussianBlur(gray,(5,5),0)

# Edge detection
edges = cv2.Canny(blur,50,150)

# Detect defects
_, thresh = cv2.threshold(gray,200,255,cv2.THRESH_BINARY_INV)

# Calculate defect percentage
defect_pixels = np.sum(thresh == 255)
total_pixels = thresh.size

defect_percentage = (defect_pixels / total_pixels) * 100

print("Defect Percentage:", defect_percentage)

# Classify condition
if defect_percentage < 5:
    severity = "Normal"
elif defect_percentage < 15:
    severity = "Moderate"
else:
    severity = "Severe"

print("Panel Condition:", severity)

# Show images
cv2.imshow("Original Image", image)
cv2.imshow("Edges", edges)
cv2.imshow("Detected Defects", thresh)

cv2.waitKey(0)
cv2.destroyAllWindows()