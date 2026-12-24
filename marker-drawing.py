import cv2
import numpy as np

block_size = 10

points = []

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("دوربین باز نشد!")
    exit()

while True:
    success, frame = camera.read()

    if not success:
        break

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    height, width, channels = rgb_frame.shape

    x_count = width // block_size
    y_count = height // block_size

    max_red_count = 0

    max_block_x = 0
    max_block_y = 0

    for x in range(x_count):
        for y in range(y_count):

            block = rgb_frame[
                y * block_size:(y + 1) * block_size,
                x * block_size:(x + 1) * block_size,
                :
            ]

            red_condition = (
                (block[:, :, 0] > 150) &
                (block[:, :, 0] > block[:, :, 1] * 1.3) &
                (block[:, :, 0] > block[:, :, 2] * 1.3)
            )

            red_pixel_count = np.sum(red_condition)

            if red_pixel_count > max_red_count:
                max_red_count = red_pixel_count

                max_block_x = x * block_size
                max_block_y = y * block_size

    if max_red_count > 0:

        center_x = max_block_x + block_size // 2
        center_y = max_block_y + block_size // 2

        points.append((center_x, center_y))

        for i in range(1, len(points)):

            previous_x, previous_y = points[i - 1]
            current_x, current_y = points[i]

            cv2.line(
                frame,
                (previous_x, previous_y),
                (current_x, current_y),
                (0, 0, 255),
                3
            )

        cv2.rectangle(
            frame,
            (max_block_x, max_block_y),
            (max_block_x + block_size, max_block_y + block_size),
            (0, 0, 255),
            2
        )

        cv2.circle(
            frame,
            (center_x, center_y),
            5,
            (0, 0, 255),
            -1
        )

    cv2.imshow("Red Drawing", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()