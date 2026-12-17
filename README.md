# 📄 Document Auto-Cropper & Cleaner
### An Image Processing Project Using Python, OpenCV & NumPy

## 🚀 About the Project

**Document Auto-Cropper & Cleaner** is a Python-based image processing tool that automatically detects, crops, straightens, and enhances document and receipt images captured using mobile phones.

When documents are photographed at different angles or under poor lighting conditions, they often contain perspective distortion, shadows, noise, and blur. This project aims to solve these problems using computer vision techniques with **OpenCV and NumPy**.

The tool processes multiple images from an input folder, detects document boundaries, applies perspective transformation, improves text visibility, and saves the cleaned results.

## ✨ Features

- 📷 **Automatic Document Detection:** Detects document boundaries using edge detection and contour analysis.
- ✂️ **Auto-Cropping:** Identifies the largest four-corner contour representing the document.
- 📐 **Perspective Correction:** Straightens tilted documents using perspective transformation.
- 🌑 **Shadow Removal:** Reduces uneven lighting and shadows using adaptive thresholding and morphological operations.
- 🔍 **Blur Detection:** Detects blurry images using Laplacian variance.
- 🧹 **Image Enhancement:** Converts documents into clean, readable black-text-on-white-background images.
- 📂 **Batch Processing:** Processes multiple images automatically from the input folder.
- 🛠️ **Debug Visualization:** Saves intermediate processing steps such as edges, contours, and warped images.
- 🖼️ **Before & After Comparison:** Generates side-by-side comparisons of original and processed images.
- ⚠️ **Error Handling:** If document corners cannot be detected, the original image is passed forward instead of crashing.

## 🧰 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| OpenCV | Image processing and document detection |
| NumPy | Array and numerical operations |
| Matplotlib (optional) | Image visualization |

## 📁 Project Structure

```text
Document-Auto-Cropper-Cleaner/
│
├── input_images/
│   └── Sample document and receipt images
│
├── output_images/
│   └── Cleaned and processed images
│
├── debug_steps/
│   └── Intermediate processing results
│
├── cropper.py
│   └── Document detection and perspective correction
│
├── cleaner.py
│   └── Blur detection and image enhancement
│
├── main.py
│   └── Batch processing and pipeline execution
│
├── requirements.txt
│   └── Project dependencies
│
├── .gitignore
│
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Document-Auto-Cropper-Cleaner.git
```

### 2. Navigate to the project directory

```bash
cd Document-Auto-Cropper-Cleaner
```

### 3. Create a virtual environment (optional)

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## ▶️ How to Run

1. Add 8–10 document or receipt images to the `input_images/` folder.
2. Include images with different angles, shadows, lighting conditions, and at least one blurry image.
3. Run the main Python script:

```bash
python main.py
```

4. Check the generated results in:

- `output_images/` – Final cleaned document images.
- `debug_steps/` – Intermediate processing images and debugging results.

## 🔬 Image Processing Workflow

The project follows these major image processing steps:

### Step 1: Image Loading and Preprocessing
- Load images using `cv2.imread()`.
- Resize images for efficient processing.
- Convert images into grayscale.
- Apply Gaussian blur to reduce noise.

### Step 2: Edge Detection and Contour Analysis
- Apply Canny edge detection.
- Find contours using `cv2.findContours()`.
- Approximate contours using `cv2.approxPolyDP()`.
- Identify the largest four-corner contour as the document boundary.

### Step 3: Perspective Transformation
- Order the detected corner points.
- Calculate the perspective transformation matrix.
- Apply `cv2.warpPerspective()` to obtain a straightened document.

### Step 4: Blur Detection
- Calculate the Laplacian variance:

```python
cv2.Laplacian(gray, cv2.CV_64F).var()
```

- Flag images with a blur score below the selected threshold (initially 100).

### Step 5: Shadow Removal and Image Enhancement
- Apply morphological operations where appropriate.
- Use adaptive thresholding to handle uneven lighting.
- Improve text visibility and produce a clean document image.

### Step 6: Save Results
- Save the final processed images.
- Store intermediate debugging images.
- Generate before-and-after comparisons.

## 📊 Threshold Tuning

The project uses configurable thresholds to improve performance under different image conditions.

| Parameter | Initial Value | Purpose |
|---|---:|---|
| Blur threshold | 100 | Flags potentially blurry images |
| Canny thresholds | Tunable | Detects document edges |
| Contour approximation | Tunable | Identifies four document corners |
| Adaptive threshold block size | Tunable | Handles uneven illumination |
| Adaptive threshold constant (C) | Tunable | Controls text/background separation |

**Note:** These are starting values, not universal settings. The best values depend on image resolution, lighting, document quality, and camera conditions.

## 📸 Expected Output

The project aims to transform:

- Tilted document photographs into straightened documents.
- Shadowed images into clearer, more readable documents.
- Noisy images into enhanced black-and-white documents.
- Blurry images into flagged images for manual review.

## 👥 Team Contributions

### Sourajit Sur
**Document Detection & Perspective Correction**
- Developed `cropper.py`.
- Implemented image loading and preprocessing.
- Applied Gaussian blur and Canny edge detection.
- Detected document boundaries using contour analysis.
- Implemented corner detection and perspective transformation.
- Added fallback handling when four document corners are not detected.

### Nikunj Agarwal
**Image Cleaning & Pipeline Integration**
- Developed `cleaner.py`.
- Implemented blur detection using Laplacian variance.
- Worked on shadow removal and adaptive thresholding.
- Developed `main.py` for batch image processing.
- Integrated the cropping and cleaning pipeline.
- Implemented output saving and before-and-after comparisons.

## 🎯 Project Objectives

- Automate document cropping and alignment.
- Improve document readability under different lighting conditions.
- Detect and flag blurry document images.
- Reduce manual image editing efforts.
- Understand practical applications of computer vision and image processing.

## 🔮 Future Improvements

- Integrate OCR (Optical Character Recognition) to extract document text.
- Support PDF generation from processed documents.
- Add automatic document orientation detection.
- Improve shadow removal for complex lighting conditions.
- Build a simple web interface for uploading and processing documents.
- Add support for real-time document scanning using a webcam.

## 📌 Conclusion

This project demonstrates how computer vision techniques can be used to automate document scanning and enhancement. By combining contour detection, perspective transformation, blur detection, and adaptive thresholding, the system aims to produce cleaner and more readable document images with minimal manual effort.

---

**Developed by:** Sourajit Sur & Nikunj Agarwal

**Technologies:** Python | OpenCV | NumPy