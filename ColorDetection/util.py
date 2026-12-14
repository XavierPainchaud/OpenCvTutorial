import numpy as np
import cv2

def get_limits(color, h_range=10, s_min=150, v_min=120):
    c = np.uint8([[color]])  # couleur en BGR
    hsvC = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)
    h = int(hsvC[0][0][0])   # int() évite le débordement uint8

    # max/min gardent H dans la plage valide d'OpenCV (0 à 179)
    lowerLimit = np.array([max(h - h_range, 0), s_min, v_min], dtype=np.uint8)
    upperLimit = np.array([min(h + h_range, 179), 255, 255], dtype=np.uint8)

    return lowerLimit, upperLimit