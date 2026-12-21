import os
import cv2
from cropper import load_image, scan_paper
from cleaner import check_blur, clean_document, create_side_by_side
from line_detector import detect_text_lines, draw_boxes
from extractor import crop_lines, save_layout

INPUT_FOLDER="input images"
OUTPUT_FOLDER="output_images"
DEBUG_FOLDER="debug"
LINES_FOLDER="debug_lines"

BLUR_THRESHOLD=100.0
SUPPORTED_EXTENSIONS=(".jpg", ".jpeg", ".png", ".bmp")


def main():
    os.makedirs(INPUT_FOLDER,exist_ok=True)
    os.makedirs(OUTPUT_FOLDER,exist_ok=True)
    os.makedirs(DEBUG_FOLDER,exist_ok=True)
    os.makedirs(LINES_FOLDER,exist_ok=True)

    files=[
        f for f in os.listdir(INPUT_FOLDER)
        if f.lower().endswith(SUPPORTED_EXTENSIONS)
    ]

    if not files:
        print(f"No images found in {INPUT_FOLDER}/. Add some photos first.")
        return

    print(f"Found {len(files)} images. Running pipeline...\\n")

    for filename in sorted(files):
        print(f"File: {filename}")
        image_path=os.path.join(INPUT_FOLDER,filename)
        name=os.path.splitext(filename)[0]

        try:
            # Load image and check blur score
            original=load_image(image_path)
            blur_score,is_blurry=check_blur(original,threshold=BLUR_THRESHOLD)
            status="BLURRY (Flagged)" if is_blurry else "CLEAR"
            print(f"Blur Score: {blur_score:.2f} -> {status}")

            # Detect paper and warp perspective
            warped=scan_paper(original,filename,debug_folder=DEBUG_FOLDER)

            # Remove shadows and binarize text
            shadow_removed,cleaned=clean_document(warped)

            # Save document outputs
            cv2.imwrite(os.path.join(OUTPUT_FOLDER,f"{name}_shadow_free.jpg"),shadow_removed)
            cv2.imwrite(os.path.join(OUTPUT_FOLDER,f"{name}_cleaned.jpg"),cleaned)
            comparison=create_side_by_side(original,cleaned)
            cv2.imwrite(os.path.join(OUTPUT_FOLDER,f"{name}_before_after.jpg"),comparison)

            # Detect text lines on the cleaned binary image
            boxes=detect_text_lines(cleaned)
            print(f"Text lines detected: {len(boxes)}")

            # Save a debug image with numbered bounding boxes
            debug_image=draw_boxes(cleaned,boxes)
            cv2.imwrite(os.path.join(DEBUG_FOLDER,f"{name}_text_lines.jpg"),debug_image)

            # Crop each line and save its layout
            lines_folder=os.path.join(LINES_FOLDER,name)
            cropped_lines=crop_lines(cleaned,boxes,lines_folder,padding=5)
            save_layout(cropped_lines,lines_folder)

            print(f"Saved {len(cropped_lines)} cropped lines.")
            print("Done!")

        except Exception as e:
            print(f"Error on {filename}: {e}")

    print("----------------------------------------")
    print("All images finished.")


if __name__ == "__main__":
    main()
