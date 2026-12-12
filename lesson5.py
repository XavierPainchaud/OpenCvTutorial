import os

import cv2

# Blurring
img = cv2.imread(os.path.join('.', 'Images', 'freelancer.jpg'))

k_size = 9
img_blur = cv2.blur(img, (k_size, k_size))
img_gaussian_blur = cv2.GaussianBlur(img, (k_size, k_size), 4)
img_median_blur = cv2.medianBlur(img, k_size)

cv2.imshow('Freelancer', img)
cv2.imshow('Freelancer Blur', img_blur)
cv2.imshow('Freelancer Gaussian Blur', img_gaussian_blur)
cv2.imshow('Freelancer Median Blur', img_median_blur)
cv2.waitKey(0)