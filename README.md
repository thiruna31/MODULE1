Module 1 - Part 1: Measuring Real-World Object Dimensions with Perspective Projection
1. Overview
This module implements a Python script that uses perspective projection equations to find the real-world size of an object (e.g., diameter of a ball or side length of a cube) from a single image. Leveraging intrinsic camera parameters and calibration, the script converts pixel measurements to physical dimensions assuming a known and measured camera-to-object distance.

Experiment validation:
You will image a physical object from a measurable distance using your camera, record that distance, and use your script to compute its real-world dimension.

2. Learning Objectives
By completing this module, you will:

Practice camera calibration and intrinsic matrix usage for metric measurements.

Apply perspective projection equations to convert pixel distances to real-world distances.

Develop a script to analyze images and extract object dimensions.

Validate your results by comparing the computed size with the actual measured size of the object.

3. Project Structure
Main Files:

measure_dimension.py
Core script. Accepts calibration data, camera-to-object distance, and an image. Computes real-world lengths using perspective equations.

calibration_data.json (or .npz)
Contains camera matrix and distortion coefficients from prior calibration.

requirements.txt
Python dependencies for running your script (e.g., opencv-python, numpy).

images/
Folder for experiment images (e.g., your ball or cube photos).

4. Dependencies and Setup
4.1. Create and activate a virtual environment (recommended)
bash
python3 -m venv venv
source venv/bin/activate    # macOS/Linux
venv\Scripts\activate       # Windows
4.2. Install requirements
bash
pip install -r requirements.txt
5. Experiment Steps
Calibrate your camera (obtain intrinsic parameters).

Place your object (ball or cube) at a known, measured distance from the camera.

Capture an image of the object.

Run the script:

Select points or regions (e.g., diameter endpoints of the ball).

Script calculates pixel distance.

Converts pixel distance to physical length using perspective equations and camera parameters.

Validate:

Measure the object's actual dimension physically (ruler, caliper).

Compare with computed result.

6. Outputs
Printed/logged pixel coordinates and distances

Computed real-world dimension (
X
X cm or mm)

Absolute error compared to measured value