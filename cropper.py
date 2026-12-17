import os
import cv2
import numpy as np


def load_image(image_path):
    image=cv2.imread(image_path)
    if image is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")
    return image


def resize_image(image, width=1000):
    ratio=width / float(image.shape[1])
    height=int(image.shape[0] * ratio)
    resized=cv2.resize(image, (width, height))
    return resized, ratio


def convert_to_grayscale(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


def apply_gaussian_blur(gray):
    return cv2.GaussianBlur(gray, (5, 5), 0)


def detect_edges(blurred):
    return cv2.Canny(blurred, 75, 200)


def find_contours(edges):
    contours, hierarchy=cv2.findContours(
        edges.copy(), cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE
    )
    return contours, hierarchy


def sort_contours_by_area(contours):
    return sorted(contours, key=cv2.contourArea, reverse=True)


def find_paper_contour(contours):
    for contour in contours:
        perimeter=cv2.arcLength(contour, True)
        approx=cv2.approxPolyDP(contour, 0.02 * perimeter, True)
        if len(approx) == 4 and cv2.isContourConvex(approx):
            return approx.reshape(4, 2)
    return None


def order_points(pts):
    rect=np.zeros((4, 2), dtype="float32")
    s=pts.sum(axis=1)
    rect[0]=pts[np.argmin(s)]
    rect[2]=pts[np.argmax(s)]

    diff=np.diff(pts, axis=1)
    rect[1]=pts[np.argmin(diff)]
    rect[3]=pts[np.argmax(diff)]
    return rect


def apply_perspective_transform(image, points):
    rect=order_points(points)
    (tl, tr, br, bl)=rect

    width_a=np.linalg.norm(br - bl)
    width_b=np.linalg.norm(tr - tl)
    height_a=np.linalg.norm(tr - br)
    height_b=np.linalg.norm(tl - bl)

    max_width=max(int(width_a), int(width_b))
    max_height=max(int(height_a), int(height_b))

    if max_width < 50 or max_height < 50:
        print("Warning: Paper crop too small, keeping original image.")
        return image.copy()

    destination=np.array(
        [
            [0, 0],
            [max_width - 1, 0],
            [max_width - 1, max_height - 1],
            [0, max_height - 1],
        ],
        dtype="float32",
    )

    matrix=cv2.getPerspectiveTransform(rect.astype("float32"), destination)
    return cv2.warpPerspective(image, matrix, (max_width, max_height))


def scan_paper(image, filename, debug_folder="debug_steps"):
    resized, ratio=resize_image(image, width=1000)
    gray=convert_to_grayscale(resized)
    blurred=apply_gaussian_blur(gray)
    edges=detect_edges(blurred)

    contours, _=find_contours(edges)
    contours=sort_contours_by_area(contours)

    contour_image=resized.copy()
    cv2.drawContours(contour_image, contours[:10], -1, (0, 255, 0), 2)

    paper_points=find_paper_contour(contours)

    if paper_points is None:
        print(f"Warning: 4 paper corners not found in {filename}, passing original forward.")
        scanned=image.copy()
    else:
        cv2.polylines(
            contour_image, [paper_points.astype("int32")], True, (0, 0, 255), 3
        )
        original_points=paper_points / ratio
        scanned=apply_perspective_transform(image, original_points)

    os.makedirs(debug_folder, exist_ok=True)
    name=os.path.splitext(filename)[0]
    cv2.imwrite(os.path.join(debug_folder, f"{name}_edges.jpg"), edges)
    cv2.imwrite(os.path.join(debug_folder, f"{name}_contours.jpg"), contour_image)
    cv2.imwrite(os.path.join(debug_folder, f"{name}_warped.jpg"), scanned)

    return scanned

