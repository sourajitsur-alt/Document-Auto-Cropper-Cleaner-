import cv2
import numpy as np


def check_blur(image, threshold=100.0):
    gray=cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    score=cv2.Laplacian(gray, cv2.CV_64F).var()
    return score, score < threshold


def remove_shadow(image):
    if len(image.shape) == 3:
        gray=cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray=image.copy()

    kernel=cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))
    background=cv2.morphologyEx(gray, cv2.MORPH_CLOSE, kernel)
    corrected=cv2.divide(gray, background, scale=255)
    return corrected


def clean_document(image):
    shadow_removed=remove_shadow(image)
    smoothed=cv2.GaussianBlur(shadow_removed, (3, 3), 0)
    adap_thresh=cv2.adaptiveThreshold(
        smoothed,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31,
        15,
    )
    kernel=cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
    cleaned=cv2.morphologyEx(adap_thresh, cv2.MORPH_CLOSE, kernel)
    return shadow_removed, cleaned


def create_side_by_side(original_bgr, cleaned_gray, target_height=800):
    cleaned_bgr=cv2.cvtColor(cleaned_gray, cv2.COLOR_GRAY2BGR)

    orig_ratio=target_height / float(original_bgr.shape[0])
    orig_resized=cv2.resize(
        original_bgr, (int(original_bgr.shape[1] * orig_ratio), target_height)
    )

    clean_ratio=target_height / float(cleaned_bgr.shape[0])
    clean_resized=cv2.resize(
        cleaned_bgr, (int(cleaned_bgr.shape[1] * clean_ratio), target_height)
    )

    # label both sides
    cv2.putText(
        orig_resized, "BEFORE", (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2
    )
    cv2.putText(
        clean_resized, "AFTER", (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 180, 0), 2
    )

    divider=np.zeros((target_height, 10, 3), dtype=np.uint8)
    combined=np.hstack((orig_resized, divider, clean_resized))
    return combined