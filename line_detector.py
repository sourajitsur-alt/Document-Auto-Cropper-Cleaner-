import cv2
import numpy as np
import os

def invert_image(img):
    inverted=cv2.bitwise_not(img)
    return inverted
