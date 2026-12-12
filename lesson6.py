import os

import cv2

# Treshold
'''
img = cv2.imread(os.path.join('.', 'Images', 'bear.jpg'))

img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

ret, tresh = cv2.threshold(img_gray, 80, 255, cv2.THRESH_BINARY)
tresh = cv2.blur(tresh, (10, 10))
ret, tresh = cv2.threshold(tresh, 80, 255, cv2.THRESH_BINARY)

cv2.imshow('img', img)
cv2.imshow('img_tresh', tresh)
cv2.waitKey(0)
'''

img = cv2.imread(os.path.join('.', 'Images', 'handwritten.jpg'))
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

tresh = cv2.adaptiveThreshold(img_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 21, 30)

cv2.imshow('img', img)
cv2.imshow('img_tresh', tresh)
cv2.waitKey(0)