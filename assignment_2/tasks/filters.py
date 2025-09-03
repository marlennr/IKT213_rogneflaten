import cv2
import numpy as np

# oppgave 8
def smoothing(image: np.ndarray) -> np.ndarray:
    """
    her kunne vi valgt flere forskjellige filter-typer:
      - box filter (alle naboene får lik vekt, gjennomsnitt)
      - median filter (tar median i stedet for gjennomsnitt, bra mot støy)
      - gaussian filter (vektene følger en klokkeform / gauss-kurve)

    jeg bruker bare GaussianBlur her:
      → kernel = 15x15, største vekten i midten, avtar mot kantene
      → gir mykere og mer "naturlig" blur enn box
    """
    return cv2.GaussianBlur(image, (15, 15), sigmaX=0, borderType=cv2.BORDER_DEFAULT)