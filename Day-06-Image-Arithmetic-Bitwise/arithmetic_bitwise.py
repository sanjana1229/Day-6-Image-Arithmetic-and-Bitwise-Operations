import cv2
import numpy as np
import argparse
import os

ap = argparse.ArgumentParser()
ap.add_argument("-i1", "--image1", required=True, help="Path to first image")
ap.add_argument("-i2", "--image2", required=True, help="Path to second image")
args = vars(ap.parse_args())

image1 = cv2.imread(args["image1"])
image2 = cv2.imread(args["image2"])

if image1 is None or image2 is None:
    print("ERROR: Could not load one or both images")
    exit()

os.makedirs("outputs", exist_ok=True)

image2 = cv2.resize(image2, (image1.shape[1], image1.shape[0]))

cv2.imshow("Image 1", image1)
cv2.imshow("Image 2", image2)
cv2.waitKey(0)

# OpenCV vs NumPy arithmetic
value1 = np.uint8([200])
value2 = np.uint8([100])

print("OpenCV Addition:", cv2.add(value1, value2))
print("NumPy Addition:", value1 + value2)

# Brightness
M = np.ones(image1.shape, dtype="uint8") * 70
brighter = cv2.add(image1, M)
cv2.imshow("Brighter Image", brighter)
cv2.imwrite("outputs/brighter.png", brighter)
cv2.waitKey(0)

# Darker
M = np.ones(image1.shape, dtype="uint8") * 70
darker = cv2.subtract(image1, M)
cv2.imshow("Darker Image", darker)
cv2.imwrite("outputs/darker.png", darker)
cv2.waitKey(0)

# Add two images
added = cv2.add(image1, image2)
cv2.imshow("Added Image", added)
cv2.imwrite("outputs/added.png", added)
cv2.waitKey(0)

# Subtract two images
subtracted = cv2.subtract(image1, image2)
cv2.imshow("Subtracted Image", subtracted)
cv2.imwrite("outputs/subtracted.png", subtracted)
cv2.waitKey(0)

# Absolute difference
abs_diff = cv2.absdiff(image1, image2)
cv2.imshow("Absolute Difference", abs_diff)
cv2.imwrite("outputs/absolute_difference.png", abs_diff)
cv2.waitKey(0)

# Image blending
blended = cv2.addWeighted(image1, 0.5, image2, 0.5, 0)
cv2.imshow("Blended Image 50-50", blended)
cv2.imwrite("outputs/blended_50_50.png", blended)
cv2.waitKey(0)

# Different blend ratios
blend_70_30 = cv2.addWeighted(image1, 0.7, image2, 0.3, 0)
cv2.imshow("Blended Image 70-30", blend_70_30)
cv2.imwrite("outputs/blended_70_30.png", blend_70_30)
cv2.waitKey(0)

# Bitwise operations using shapes
rectangle = np.zeros((300, 300), dtype="uint8")
circle = np.zeros((300, 300), dtype="uint8")

cv2.rectangle(rectangle, (50, 50), (250, 250), 255, -1)
cv2.circle(circle, (150, 150), 120, 255, -1)

bitwise_and = cv2.bitwise_and(rectangle, circle)
bitwise_or = cv2.bitwise_or(rectangle, circle)
bitwise_xor = cv2.bitwise_xor(rectangle, circle)
bitwise_not = cv2.bitwise_not(circle)

cv2.imshow("Rectangle", rectangle)
cv2.imshow("Circle", circle)
cv2.imshow("AND", bitwise_and)
cv2.imshow("OR", bitwise_or)
cv2.imshow("XOR", bitwise_xor)
cv2.imshow("NOT Circle", bitwise_not)

cv2.imwrite("outputs/rectangle.png", rectangle)
cv2.imwrite("outputs/circle.png", circle)
cv2.imwrite("outputs/bitwise_and.png", bitwise_and)
cv2.imwrite("outputs/bitwise_or.png", bitwise_or)
cv2.imwrite("outputs/bitwise_xor.png", bitwise_xor)
cv2.imwrite("outputs/bitwise_not.png", bitwise_not)

cv2.waitKey(0)

# Masking
height, width = image1.shape[:2]

mask = np.zeros(image1.shape[:2], dtype="uint8")
cv2.rectangle(mask, (width // 4, height // 4), (3 * width // 4, 3 * height // 4), 255, -1)

masked = cv2.bitwise_and(image1, image1, mask=mask)

cv2.imshow("Mask", mask)
cv2.imshow("Masked Image", masked)

cv2.imwrite("outputs/mask.png", mask)
cv2.imwrite("outputs/masked_image.png", masked)

cv2.waitKey(0)

# Final comparison grid
added_resized = cv2.resize(added, (250, 200))
sub_resized = cv2.resize(subtracted, (250, 200))
blend_resized = cv2.resize(blended, (250, 200))
mask_resized = cv2.resize(masked, (250, 200))

top = np.hstack([added_resized, sub_resized])
bottom = np.hstack([blend_resized, mask_resized])
summary = np.vstack([top, bottom])

cv2.imshow("Day 6 Summary", summary)
cv2.imwrite("outputs/day6_summary.png", summary)

cv2.waitKey(0)
cv2.destroyAllWindows()

print("Day 6 completed successfully!")
print("All output images are saved in the outputs folder.")