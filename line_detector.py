import cv2
import numpy as np
import os

def invert_image(img):
    inverted=cv2.bitwise_not(img)
    return inverted

def merge_text_lines(inverted):
    kernel=cv2.getStructuringElement(cv2.MORPH_RECT,(20,3))
    dilated=cv2.dilate(inverted,kernel,iterations=1)
    return dilated

def find_text_contours(dilated):
    contours, hierarchy=cv2.findContours(dilated.copy(),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    return contours

def get_bounding_boxes(contours):
    boxes=[]

    for contour in contours:
        x,y,w,h=cv2.boundingRect(contour)
        area=cv2.contourArea(contour)
        if w<15 or h<5 or area<20:
            continue
        aspect_ratio=w/float(h)
        if aspect_ratio < 1.0:
            continue
        boxes.append((x,y,w,h))

    return boxes

def sort_boxes(boxes):
    boxes=sorted(boxes,key=lambda b: b[1])
    return boxes
