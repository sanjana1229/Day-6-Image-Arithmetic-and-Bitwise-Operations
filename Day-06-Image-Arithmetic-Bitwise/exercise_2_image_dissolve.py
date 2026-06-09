import cv2

image1 = cv2.imread("test_image.png")
image2 = cv2.imread("test_pattern.png")

if image1 is None or image2 is None:
    print("Images not found!")
    exit()

image2 = cv2.resize(image2, (image1.shape[1], image1.shape[0]))

print("Creating dissolve transition...")

for i in range(51):
    alpha = i / 50
    beta = 1 - alpha

    blended = cv2.addWeighted(image1, beta, image2, alpha, 0)

    cv2.putText(
        blended,
        f"Dissolve: {int(alpha*100)}%",
        (10, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    cv2.imshow("Exercise 2 - Image Dissolve", blended)

    key = cv2.waitKey(100)

    if key == 27:
        break

cv2.imwrite("outputs/exercise_2_dissolve_final.png", blended)

print("Saved: outputs/exercise_2_dissolve_final.png")

cv2.destroyAllWindows()