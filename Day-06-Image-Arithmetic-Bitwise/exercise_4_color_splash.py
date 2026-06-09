import cv2
import numpy as np

image = cv2.imread("test_image.png")

if image is None:
    print("Image not found!")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
gray_bgr = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

# Create circular mask
mask = np.zeros(image.shape[:2], dtype="uint8")

center = (
    image.shape[1] // 2,
    image.shape[0] // 2
)

radius = min(image.shape[0], image.shape[1]) // 4

cv2.circle(mask, center, radius, 255, -1)

# Invert mask
mask_inv = cv2.bitwise_not(mask)

# Keep color inside circle
inside = cv2.bitwise_and(image, image, mask=mask)

# Grayscale outside circle
outside = cv2.bitwise_and(gray_bgr, gray_bgr, mask=mask_inv)

# Combine
result = cv2.add(inside, outside)

# Draw green circle boundary
cv2.circle(result, center, radius, (0, 255, 0), 2)

cv2.imshow("Color Splash Effect", result)

cv2.imwrite("outputs/exercise_4_color_splash.png", result)

cv2.waitKey(0)
cv2.destroyAllWindows()