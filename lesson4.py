import os 
import cv2

# Color space 
# Pour les constantes possible comme cv2.COLOR_BGR2RGB, etc.
# https://docs.opencv.org/5.0/main_modules/imgproc_color_conversions.html#color-space-conversions

img = cv2.imread(os.path.join('.', 'Images', 'bird.jpg'))

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
img_hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

cv2.imshow('img_bird', img)
cv2.imshow('img_bird_rgb', img_rgb)
cv2.imshow('img_bird_gray', img_gray)
cv2.imshow('img_bird_hsv', img_hsv)
cv2.waitKey(0)