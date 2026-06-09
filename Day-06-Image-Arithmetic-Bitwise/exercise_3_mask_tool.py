import cv2
import numpy as np

image = cv2.imread("test_image.png")

if image is None:
    print("Image not found!")
    exit()

mask = np.zeros(image.shape[:2], dtype="uint8")

drawing = False
ix, iy = -1, -1

def draw_rectangle(event, x, y, flags, param):
    global ix, iy, drawing, mask

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        ix, iy = x, y

    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            temp_mask = np.zeros(image.shape[:2], dtype="uint8")
            cv2.rectangle(temp_mask, (ix, iy), (x, y), 255, -1)

            preview = image.copy()
            colored = cv2.cvtColor(temp_mask, cv2.COLOR_GRAY2BGR)
            preview = cv2.addWeighted(preview, 0.7, colored, 0.3, 0)

            cv2.imshow("Mask Tool", preview)

    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        cv2.rectangle(mask, (ix, iy), (x, y), 255, -1)

cv2.namedWindow("Mask Tool")
cv2.setMouseCallback("Mask Tool", draw_rectangle)

print("Draw a rectangle using the mouse")
print("Press S to save")
print("Press R to reset")
print("Press ESC to exit")

while True:

    display = image.copy()

    colored_mask = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
    display = cv2.addWeighted(display, 0.7, colored_mask, 0.3, 0)

    cv2.imshow("Mask Tool", display)

    key = cv2.waitKey(1) & 0xFF

    if key == ord("s"):
        result = cv2.bitwise_and(image, image, mask=mask)

        cv2.imshow("Masked Result", result)

        cv2.imwrite("outputs/exercise_3_mask.png", mask)
        cv2.imwrite("outputs/exercise_3_result.png", result)

        print("Saved successfully!")

    elif key == ord("r"):
        mask = np.zeros(image.shape[:2], dtype="uint8")
        print("Mask reset")

    elif key == 27:
        break

cv2.destroyAllWindows()