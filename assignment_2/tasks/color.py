import cv2
import numpy as np

# oppgave 5

def grayscale(image: np.ndarray) -> np.ndarray:
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# oppgave 6 
def hsv(image: np.ndarray) -> np.ndarray:
    return cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# oppgave 7
def hue_shifted(image: np.ndarray, emptyPictureArray: np.ndarray, hue: int) -> np.ndarray:
    hsv_img = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    H, S, V = cv2.split(hsv_img)
    H = ((H.astype(np.int16) + int(hue)) % 180).astype(np.uint8)
    shifted = cv2.merge([H, S, V])
    out_bgr = cv2.cvtColor(shifted, cv2.COLOR_HSV2BGR)
    emptyPictureArray[:] = out_bgr
    return emptyPictureArray

# oppgave 4 
def copy(image: np.ndarray, emptyPictureArray: np.ndarray) -> np.ndarray:
    emptyPictureArray[:] = image
    return emptyPictureArray