import cv2
import numpy as np


camera_info = {
    "camera": "Integrated Camera (13d3:54b1)",
    "platform": "Windows NT 10.0; Win64; x64",
    "camera_matrix": [
        [918.9160446178244, 0, 649.4148774115072],
        [0, 921.2047676865302, 351.7021672949045],
        [0, 0, 1]
    ],
    "distortion_coefficients": [
        -0.15101569283403055,
        0.4186850998238049,
        -0.00485476604292975,
        0.00011583338686500792,
        -0.38896709759760567
    ]
}


camera_matrix = np.array(camera_info["camera_matrix"])
print("Updated camera matrix:\n", camera_matrix)


x1, y1 = 637, 352
x2, y2 = 991, 350

Z = 28.0

fx = camera_matrix[0, 0]
fy = camera_matrix[1, 1]

dx_pix = abs(x2 - x1)
dy_pix = abs(y2 - y1)


dx_world = (dx_pix * Z) / fx
dy_world = (dy_pix * Z) / fy
diag = np.sqrt(dx_world**2 + dy_world**2)


print("\nCamera Dimension Measurement:")
print(f"Clicked Points: P1=({x1},{y1}), P2=({x2},{y2})")
print(f"Z = {Z:.2f} cm")
print(f"Δx_pixels = {dx_pix}, Δy_pixels = {dy_pix}\n")
print(f"ΔX_world = {dx_world:.4f} cm")
print(f"ΔY_world = {dy_world:.4f} cm")
print(f"Diagonal distance = {diag:.4f} cm\n")
