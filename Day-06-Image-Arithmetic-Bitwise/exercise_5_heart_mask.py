import cv2
import numpy as np

def create_heart_mask(size):

    mask = np.zeros((size, size), dtype="uint8")
    center = size // 2

    for y in range(size):
        for x in range(size):

            x_norm = (x - center) / center
            y_norm = (y - center) / center

            value = (
                (x_norm**2 + y_norm**2 - 0.8)**3
                - x_norm**2 * y_norm**3
            )

            if value <= 0:
                mask[y, x] = 255

    return mask

image1 = cv2.imread("test_image.png")
image2 = cv2.imread("test_pattern.png")

if image1 is None or image2 is None:
    print("Images not found!")
    exit()

size = 400

image1 = cv2.resize(image1, (size, size))
image2 = cv2.resize(image2, (size, size))

heart = create_heart_mask(size)
heart_inv = cv2.bitwise_not(heart)

result1 = cv2.bitwise_and(image1, image1, mask=heart)
result2 = cv2.bitwise_and(image2, image2, mask=heart_inv)

final = cv2.add(result1, result2)

contours, _ = cv2.findContours(
    heart,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

cv2.drawContours(final, contours, -1, (0, 255, 0), 3)

cv2.imshow("Heart Mask", heart)
cv2.imshow("Heart Blend Result", final)

cv2.imwrite("outputs/exercise_5_heart_mask.png", heart)
cv2.imwrite("outputs/exercise_5_heart_result.png", final)

cv2.waitKey(0)
cv2.destroyAllWindows()