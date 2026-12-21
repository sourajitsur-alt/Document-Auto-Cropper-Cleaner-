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

def draw_boxes(img, boxes):
    debug_image=cv2.cvtColor(img,cv2.COLOR_GRAY2BGR)
    for i,(x,y,w,h) in enumerate(boxes):
        cv2.rectangle(debug_image,(x,y),(x+w,y+h),(0,255,0),2)
        cv2.putText(debug_image,str(i+1),(x,max(y-5,15)),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,0),1)
    return debug_image

def detect_text_lines(img):
    inverted=invert_image(img)
    dilated=merge_text_lines(inverted)
    contours=find_text_contours(dilated)
    boxes=get_bounding_boxes(contours)
    boxes=sort_boxes(boxes)

    return boxes