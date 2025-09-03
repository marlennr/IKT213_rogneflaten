import numpy as np
from tasks.io import load_img, save_img
from tasks.geometry import padding, crop, resize, rotation
from tasks.color import grayscale, hsv, hue_shifted, copy as copy_into
from tasks.filters import smoothing

def run_all():
    src_name = "lena-2.png"
    img = load_img(src_name)

    save_img(padding(img, 100), "pad_reflect.png")

    h, w = img.shape[:2]
    x0, y0 = 80, 80
    x1, y1 = w - 130, h - 130
    save_img(crop(img, x0, x1, y0, y1), "crop_face.png")

    save_img(resize(img, 200, 200), "resized_200.png")

    empty_same = np.zeros_like(img)
    save_img(copy_into(img, empty_same), "copy_manual.png")

    save_img(grayscale(img), "gray_bt601.png")
    save_img(hsv(img), "hsv_cv.png")

    buf = np.zeros_like(img)
    save_img(hue_shifted(img, buf, hue=50), "hue_plus50.png")

    save_img(smoothing(img), "blur_gauss15.png")

    save_img(rotation(img, 90), "rot_90.png")
    save_img(rotation(img, 180), "rot_180.png")