# Document Auto-Cropper & Cleaner

An image-processing project built using **Python, OpenCV, and NumPy** that automatically detects document boundaries, corrects perspective distortion, improves document quality, detects text lines, and extracts individual text lines from document images.

The project is designed to process document images captured using mobile phones, including tilted documents and images affected by shadows or uneven lighting.

## Features

- **Document Detection:** Detects the document boundary from an input image.
- **Automatic Cropping:** Identifies the document area and crops it.
- **Perspective Transformation:** Corrects tilted documents and transforms them into a top-down view.
- **Image Cleaning:** Applies image-processing techniques to reduce shadows and improve readability.
- **Blur Detection:** Uses Laplacian variance to estimate image sharpness.
- **Text Line Detection:** Detects individual text lines using morphological operations and contour detection.
- **Line Extraction:** Extracts detected text lines and saves them as separate images.
- **Layout Saving:** Stores extracted line information in a JSON file.

## Technologies Used

- Python
- OpenCV
- NumPy
- JSON

## Project Structure

```text
Document-Auto-Cropper-Cleaner/
│
├── cropper.py
├── cleaner.py
├── line_detector.py
├── extractor.py
├── main_updated.py
├── test_extractor.py
│
├── line_test_images/
│   ├── 01_letter.png
│   ├── 02_receipt.png
│   └── 03_close_lines.png
│
├── output_images/
│
├── debug_lines/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone (https://github.com/sourajitsur-alt/Document-Auto-Cropper-Cleaner-.git)
```

### 2. Navigate to the project directory

```bash
cd Document-Auto-Cropper-Cleaner
```

### 3. Create a virtual environment (optional)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install opencv-python numpy
```

Alternatively, if you have a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

## How It Works

The project is divided into different modules, with each module responsible for a specific image-processing task.

| Module | Responsibility |
|---|---|
| `cropper.py` | Loads images, detects document boundaries, and corrects perspective. |
| `cleaner.py` | Detects blur, reduces shadows, and improves document readability. |
| `line_detector.py` | Detects text lines using image processing and contour detection. |
| `extractor.py` | Extracts individual text lines and saves layout information in JSON format. |
| `main_updated.py` | Integrates the different processing modules. |

## Image Processing Techniques

The project uses several OpenCV techniques:

- Grayscale Conversion
- Gaussian Blur
- Adaptive Thresholding
- Canny Edge Detection
- Contour Detection
- Polygon Approximation
- Perspective Transformation
- Morphological Operations (Dilation and Opening)
- Laplacian Variance for Blur Detection

## Running the Project

To run the integrated document-processing pipeline:

```bash
python main_debug.py
```

Make sure the required input images are available in their respective input folders.

## Output

The project generates processed document images, debug images, extracted text-line images, and JSON layout information.

Example output structure:

```text
output_images/
│
└── extractor_test/
    ├── cropped_lines/
    │   ├── line_1.png
    │   ├── line_2.png
    │   └── ...
    │
    └── layout.json
```

## Future Improvements

- Integrate OCR to recognize extracted text.
- Improve document detection for complex backgrounds.
- Support batch processing of multiple documents.
- Improve text-line detection for closely spaced lines.
- Export extracted text into searchable PDF files.

## Author

**Nikunj Agarwal**:
GitHub: [Nikunj-Agarwal28] (https://github.com/Nikunj-Agarwal28)

**Sourajit Sur**
GitHub: [sourajitsur-alt] (https://github.com/sourajitsur-alt)
---
*Built as a practical computer vision project using Python and OpenCV.*

