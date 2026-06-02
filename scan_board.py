import cv2
import numpy as np

img = cv2.imread("screen.jpg")

TL = (34, 870)
TR = (1040, 870)

BL = (32, 2025)
BR = (1042, 2022)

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

        hsv = cv2.cvtColor(
            crop,
            cv2.COLOR_BGR2HSV
        )

        # 초록색
        green = cv2.inRange(
            hsv,
            (35, 40, 40),
            (90, 255, 255)
        )

        green_count = int(
            np.sum(green > 0)
        )

        # 빨간색
        red1 = cv2.inRange(
            hsv,
            (0, 80, 80),
            (10, 255, 255)
        )

        red2 = cv2.inRange(
            hsv,
            (170, 80, 80),
            (180, 255, 255)
        )

        red = red1 + red2

        red_count = int(
            np.sum(red > 0)
        )

        gray = cv2.cvtColor(
            crop,
            cv2.COLOR_BGR2GRAY
        )

        circles = cv2.HoughCircles(
            gray,
            cv2.HOUGH_GRADIENT,
            dp=1,
            minDist=20,
            param1=50,
            param2=20,
            minRadius=20,
            maxRadius=35
        )

        circle_found = circles is not None

        if red_count > 300:
            print(
                f"({r},{c}) MY_ROOK"
            )

        elif circle_found and green_count > 200:
            print(
                f"({r},{c}) ENEMY_PIECE"
            )

        else:
            print(
                f"({r},{c}) EMPTY"
            )