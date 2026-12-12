import os

import cv2

"""
############### Images ###############

# Read image
image_path = os.path.join('.', 'Images', 'IMG_1261.jpg')
image = cv2.imread(image_path)

# Write image
cv2.imwrite(os.path.join('.', 'Images', 'IMG_1261_2.jpg'), image)

# Visualize image
cv2.imshow('Image Cooper', image)
cv2.waitKey(0)
"""

"""
############### Videos ###############

# Read video
video_path = os.path.join('.', 'Videos', 'Swing_001.MOV')
video = cv2.VideoCapture(video_path)
# width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
# height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))

# print(f"Résolution : {width} x {height}")

# Visualize video
ret = True
while ret:
    ret, frame = video.read()
    
    if ret:
        frame = cv2.resize(frame, (540, 960))
        cv2.imshow('frame', frame)
        cv2.waitKey(4)
video.release()
cv2.destroyAllWindows()
"""

############### Webcam ###############

# Read webcam
webcam = cv2.VideoCapture(0)

# Visualize webcam

while True:
    ret, frame = webcam.read()
    
    cv2.imshow('frame', frame)
    if cv2.waitKey(40) & 0xFF == ord('q'):
        break
    
webcam.release()
cv2.destroyAllWindows()