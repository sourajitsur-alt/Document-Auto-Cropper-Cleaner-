import cv2
import os

from line_detector import invert_image
from line_detector import merge_text_lines
from line_detector import detect_text_lines
from line_detector import draw_boxes

input_folder="line_test_images"
output_folder="debug_lines"

os.makedirs(output_folder,exist_ok=True)

for filename in os.listdir(input_folder):

    if not filename.lower().endswith((".png",".jpg",".jpeg")):
        continue

    print("\nProcessing:",filename)

    try:
        image_path=os.path.join(input_folder,filename)

        img=cv2.imread(image_path,cv2.IMREAD_GRAYSCALE)

        if img is None:
            print("Could not read image:",filename)
            continue

        name=os.path.splitext(filename)[0]

        # Invert image
        inverted=invert_image(img)

        # Merge nearby text
        dilated=merge_text_lines(inverted)

        # Detect text lines
        boxes=detect_text_lines(img)

        # Draw bounding boxes
        result=draw_boxes(img,boxes)

        # Save intermediate images
        cv2.imwrite(os.path.join(output_folder,name+"_inverted.png"),inverted)

        cv2.imwrite(os.path.join(output_folder,name+"_dilated.png"),dilated)

        cv2.imwrite(os.path.join(output_folder,name+"_result.png"),result)

        print("Detected text lines:",len(boxes))
        print("Saved successfully!")

    except Exception as e:
        print("Error:",filename,e)

print("\nTesting completed!")