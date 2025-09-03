import os
import cv2
import numpy as np

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
OUT_DIR  = os.path.join(os.path.dirname(os.path.dirname(__file__)), "utdata")


def load_img(name: str) -> np.ndarray:
    return cv2.imread(os.path.join(DATA_DIR, name), cv2.IMREAD_COLOR)


def save_img(img: np.ndarray, name: str) -> str:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, name)
    cv2.imwrite(path, img)
    return path