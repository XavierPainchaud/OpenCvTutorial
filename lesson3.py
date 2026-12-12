import os

import cv2

#Resize
'''
img = cv2.imread(os.path.join('.', 'Images', 'IMG_1275.jpg'))

resized_img = cv2.resize(img, (640, 480))

print(img.shape)
print(resized_img.shape)

cv2.imshow('img', img)
cv2.imshow('Image', resized_img)
cv2.waitKey(0)
'''

# Crop

img = cv2.imread(os.path.join('.', 'Images', 'IMG_1275.jpg'))
#print(img.shape)
resized_img = cv2.resize(img, (720, 960))
#print(resized_img.shape)
cropped_img = resized_img[300:960, 0:720]

cv2.imshow('img1', resized_img)
cv2.imshow('img', cropped_img)
cv2.waitKey(0)