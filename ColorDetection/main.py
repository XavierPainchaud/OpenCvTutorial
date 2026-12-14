import cv2
import numpy as np

from util import get_limits

yellow = [0, 255, 255]  # jaune en BGR

def nothing(x):
    pass

cap = cv2.VideoCapture(0)

# Fenêtre de contrôle avec les paramètres à ajuster en direct
cv2.namedWindow('controls')
cv2.createTrackbar('H range', 'controls', 10, 30, nothing)
cv2.createTrackbar('S min', 'controls', 150, 255, nothing)
cv2.createTrackbar('V min', 'controls', 120, 255, nothing)
cv2.createTrackbar('Min area', 'controls', 800, 10000, nothing)

kernel = np.ones((5, 5), np.uint8)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Lecture des trackbars
    h_range = cv2.getTrackbarPos('H range', 'controls')
    s_min = cv2.getTrackbarPos('S min', 'controls')
    v_min = cv2.getTrackbarPos('V min', 'controls')
    min_area = cv2.getTrackbarPos('Min area', 'controls')

    # Flou avant HSV pour réduire le bruit de la caméra
    blurred = cv2.GaussianBlur(frame, (7, 7), 0)
    hsvImage = cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV)

    lowerLimit, upperLimit = get_limits(yellow, h_range, s_min, v_min)
    mask = cv2.inRange(hsvImage, lowerLimit, upperLimit)

    # Nettoyage du masque
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)   # enlève les petits points
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)  # bouche les trous

    # Un rectangle par objet, en ignorant les trop petits
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for cnt in contours:
        if cv2.contourArea(cnt) > min_area:
            x, y, w, h = cv2.boundingRect(cnt)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)

    cv2.imshow('frame', frame)
    cv2.imshow('mask', mask)  # ce que l'algo considère comme jaune

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()