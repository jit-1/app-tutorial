# import numpy as np
# import cv2


# def compute_mean_color(image):
#     return np.mean(image, (0, 1)).astype(float)


# def main():
#     # read example image from file
#     image = cv2.imread("example.jpg")

#     # compute mean color
#     mean_color = compute_mean_color(image)

#     # print mean color
#     print(mean_color)


# if __name__ == "__main__":
#     main()

import numpy as np

from waggle.data.vision import Camera


def compute_mean_color(image):
    return np.mean(image, (0, 1)).astype(float)


def main():
    # open camera and take snapshot
    with Camera('file://example.jpg') as camera:
        snapshot = camera.snapshot()

    # compute mean color
    mean_color = compute_mean_color(snapshot.data)

    # print mean color
    print(mean_color)


if __name__ == "__main__":
    main()