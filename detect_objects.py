import cv2
from matplotlib import pyplot as plt

# Step 1: Load the image
img = cv2.imread("image.jpeg")

# Check if image is loaded
if img is None:
    print("Error: Image not found!")
    exit()

# Step 2: Convert image color formats
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

import os
import xml.etree.ElementTree as ET

# Step 3: Load Haar Cascade classifier
cascade_path = os.path.abspath("haarcascade_stop.xml")
if not os.path.isfile(cascade_path):
    print(f"Error: Haar cascade file not found at: {cascade_path}")
    exit()

# Quick pre-check: ensure file is valid XML and not corrupted
try:
    ET.parse(cascade_path)
except ET.ParseError as e:
    size = os.path.getsize(cascade_path)
    print(f"Error: Haar cascade XML is not well-formed (size={size} bytes): {e}")
    print("Action: Re-download the cascade file or obtain a valid XML in OpenCV cascade format.")
    # Show small sample for debugging
    try:
        with open(cascade_path, "rb") as f:
            sample = f.read(512)
            print("File sample (first 512 bytes):", sample[:512])
    except Exception:
        pass
    exit()

# Try loading the cascade; catch any exception (including SystemError)
try:
    stop_cascade = cv2.CascadeClassifier(cascade_path)
except Exception as e:
    print("Error while creating CascadeClassifier:", repr(e))
    print("OpenCV indicated the input file may be invalid. Try re-downloading the cascade file or use a built-in cascade for testing.")
    exit()

# Check if classifier loaded
if stop_cascade.empty():
    print(f"Error: Haar cascade failed to load (file may be invalid): {cascade_path}")
    print("Tip: Test with a built-in cascade: cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'")
    exit()

# Step 4: Detect objects
objects = stop_cascade.detectMultiScale(
    img_gray,
    scaleFactor=1.1,
    minNeighbors=5,
    minSize=(20, 20)
)

# Step 5: Draw rectangles
for (x, y, w, h) in objects:
    cv2.rectangle(
        img_rgb,
        (x, y),
        (x + w, y + h),
        (0, 255, 0),
        3
    )

# Step 6: Display result
plt.figure(figsize=(8, 6))
plt.imshow(img_rgb)
plt.axis("off")
plt.title("Object Detection using Haar Cascade")
plt.show()
