import os
import cv2

img = cv2.imread(os.path.join('.', 'Images', 'whiteboard.jpg'))
print(img.shape)
#line
cv2.line(img, (0, 0), (250, 250), (255, 0, 0), 5)

# rectangle
cv2.rectangle(img, (10, 10), (200, 200), (0, 255, 0), 3)

# circle
cv2.circle(img, (300, 300), 50, (0, 0, 255), 3)

# text
cv2.putText(img, 'Hello, OpenCV!', (1250//2, 1250//2), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 125, 0), 2)

cv2.imshow('Image', img)
cv2.waitKey(0)