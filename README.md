# OpenCV and Computer Vision Experiments

This repository contains a few Python scripts and a notebook for experimenting with OpenCV image processing and face detection.

## Files

- `camera_facial_recognition.py` — opens a local webcam, detects faces with an OpenCV Haar cascade and draws a generic “Face Detected” label.
- `facial_recognition_enhanced.py` — uses Dlib or an OpenCV Haar cascade to locate face regions, and includes batch-processing and statistics helpers.
- `demo_facial_recognition.ipynb` — notebook demonstrating the current face-detection helpers.
- `google_images_downloader.py` — placeholder image-collection functions. The Bing and Unsplash methods do not currently download images.
- `Deep Learning CV` — a template for future deep-learning computer-vision work; preprocessing and model inference are not implemented.

## Important distinction

Despite some legacy filenames and class names, the current code detects face regions only. It does not identify a person, recognise a celebrity or compare a face against a trained identity model. The static celebrity metadata dictionary is an example data structure and is not used to identify anyone.

## Setup

Use Python 3.9 or later. Install the packages needed for the script you plan to run. The full requirements file includes optional libraries and may be heavier than necessary for basic Haar-cascade detection.

For the webcam example, connect a camera and run:

    python camera_facial_recognition.py

For image-based detection, call the helper methods in facial_recognition_enhanced.py with a local image path.

## Privacy and responsible use

Face detection can process images of identifiable people. Obtain consent where appropriate, avoid collecting sensitive images, and do not use this code for identity verification, surveillance or decisions about individuals. Check image licensing and website terms before collecting images.

This repository is a set of learning examples, not a validated biometric system.
