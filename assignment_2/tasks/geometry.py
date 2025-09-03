import cv2
import numpy as np

# oppgave 1
def padding(image: np.ndarray, border_width: int) -> np.ndarray:

    return cv2.copyMakeBorder(
        image, border_width, border_width, border_width, border_width,
        borderType=cv2.BORDER_REFLECT
    )

# oppgave 2
def crop(image: np.ndarray, x0: int, x1: int, y0: int, y1: int) -> np.ndarray:

    return image[y0:y1, x0:x1]

# oppgave 3
def resize(image: np.ndarray, width: int, height: int) -> np.ndarray:

    return cv2.resize(image, (width, height), interpolation=cv2.INTER_LINEAR)

# oppgave 9
def rotation(image: np.ndarray, rotation_angle: int) -> np.ndarray:
    """
      original 2x3:
        A B C
        D E F
      blir 3x2:
        D A
        E B
        F C
      (radene blir kolonner, og rekkefølgen snus)

    180° (ROTATE_180):
      original 2x3:
        A B C
        D E F
      blir:
        F E D
        C B A
    """
    if rotation_angle == 90:
        return cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
    if rotation_angle == 180:
        return cv2.rotate(image, cv2.ROTATE_180)
    return image

