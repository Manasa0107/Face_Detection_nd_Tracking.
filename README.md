# Face_Detection_nd_Tracking.
This project implements a simple face detection and automatic image capture system using Python, OpenCV, and Haarcascade classifiers. The script uses a webcam to detect human faces in real-time and saves multiple cropped face images into a labeled dataset directory, making it useful for building datasets for face recognition or machine learning applications.

1>>> Features
- Real-time face detection using Haarcascade classifier
- Automatic saving of detected face images into a user-named folder (supports dataset creation for ML/AI)
- Customizable number of face samples to capture
- Image preprocessing (grayscale conversion and face cropping)
- Easy folder structure management for dataset organization

2>>> Requirements
- Python 3.x
- OpenCV (cv2)
- Haarcascade XML file for face detection

3>>> How it Works
- The script initializes a webcam video stream and scans each frame for faces.
- Detected face regions are cropped, resized, and saved as individual images inside a dataset subfolder named after the person or label.
- The process helps in collecting labeled facial samples easily, facilitating later training for facial recognition models.

