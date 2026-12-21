import cv2 
import numpy as np
import os
import json

def crop_lines(img,boxes,output_folder,padding=5):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    cropped_lines=[]
    for i,(x,y,w,h) in enumerate(boxes):
        x1=max(x-padding,0)
        y1=max(y-padding,0)
        x2=min(x+w+padding,img.shape[1])
        y2=min(y+h+padding,img.shape[0])

        cropped=img[y1:y2,x1:x2]
        if cropped.size==0:
            continue
        filename=f"line_{i+1:03d}.png"
        path=os.path.join(output_folder,filename)

        if not cv2.imwrite(path,cropped):
            raise IOError(f"Could not save {path}")

        cropped_lines.append({"line_number":i+1,"filename":filename,"x":x,"y":y,"w":w,"h":h})

    return cropped_lines

import json

def save_layout(cropped_lines,output_folder):
    os.makedirs(output_folder,exist_ok=True)

    path=os.path.join(output_folder,"layout.json")

    with open(path,"w",encoding="utf-8") as file:
        json.dump(cropped_lines,file,indent=4,ensure_ascii=False)



    
