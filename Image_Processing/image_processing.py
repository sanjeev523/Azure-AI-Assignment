import cv2
import numpy as np

img = np.zeros((100,100,3), dtype=np.uint8)

blur = cv2.GaussianBlur(img,(5,5),0)

print("Image Processing Successful")