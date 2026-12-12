import os
import cv2

img = cv2.imread(os.path.join('.', 'Images', 'birds.jpg'))

img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

ret, tres = cv2.threshold(img_gray, 127, 255, cv2.THRESH_BINARY_INV)
contours, hierarchy = cv2.findContours(tres, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

for ct in contours:
    if cv2.contourArea(ct) > 10:
        #cv2.drawContours(img, [ct], -1, (0, 255, 0), 3)
        x1, y1, w, h = cv2.boundingRect(ct)
        
        cv2.rectangle(img, (x1, y1), (x1 + w, y1 + h), (0, 255, 0), 3)

cv2.imshow('Image', img)
cv2.imshow('Threshold', tres)
cv2.waitKey(0)