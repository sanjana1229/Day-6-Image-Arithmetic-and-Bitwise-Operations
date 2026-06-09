import cv2
import numpy as np

def adjust_brightness_contrast(image, brightness=0, contrast=0):
    bright = cv2.add(image, np.ones(image.shape, dtype="uint8") * brightness)
    contrast_value = contrast / 127.0
    adjusted = cv2.addWeighted(bright, 1 + contrast_value, bright, 0, -127 * contrast_value)
    return np.clip(adjusted, 0, 255).astype("uint8")

image = cv2.imread("test_image.png")

if image is None:
    print("ERROR: test_image.png not found")
    exit()

print("Controls:")
print("b = increase brightness")
print("d = decrease brightness")
print("c = increase contrast")
print("x = decrease contrast")
print("r = reset")
print("s = save")
print("ESC = exit")

brightness = 0
contrast = 0

while True:
    adjusted = adjust_brightness_contrast(image, brightness, contrast)

    cv2.putText(adjusted, f"Brightness: {brightness}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    cv2.putText(adjusted, f"Contrast: {contrast}", (10, 65),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    cv2.imshow("Exercise 1 - Brightness and Contrast", adjusted)

    key = cv2.waitKey(0) & 0xFF

    if key == ord("b"):
        brightness = min(255, brightness + 20)
    elif key == ord("d"):
        brightness = max(0, brightness - 20)
    elif key == ord("c"):
        contrast = min(127, contrast + 20)
    elif key == ord("x"):
        contrast = max(-127, contrast - 20)
    elif key == ord("r"):
        brightness = 0
        contrast = 0
    elif key == ord("s"):
        cv2.imwrite("outputs/exercise_1_brightness_contrast.png", adjusted)
        print("Saved: outputs/exercise_1_brightness_contrast.png")
    elif key == 27:
        break

cv2.destroyAllWindows()