import cv2
import os

img = cv2.imread("screen.jpg")

TL = (35, 870)
TR = (1040, 870)

BL = (32, 2025)
BR = (1042, 2022)

os.makedirs("cells", exist_ok=True)

for r in range(9):

    left_x = TL[0] + (BL[0] - TL[0]) * r / 8
    left_y = TL[1] + (BL[1] - TL[1]) * r / 8

    right_x = TR[0] + (BR[0] - TR[0]) * r / 8
    right_y = TR[1] + (BR[1] - TR[1]) * r / 8

    for c in range(8):

        x = int(
            left_x +
            (right_x - left_x) * c / 7
        )

        y = int(
            left_y +
            (right_y - left_y) * c / 7
        )

        crop = img[
            max(0, y - 40):min(img.shape[0], y + 40),
            max(0, x - 40):min(img.shape[1], x + 40)
        ]

        cv2.imwrite(
            f"cells/{r}_{c}.png",
            crop
        )

        print(
            f"saved {r}_{c}.png"
        )

print()
print("DONE")