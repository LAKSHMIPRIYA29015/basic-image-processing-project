from flask import Flask, render_template, request
import cv2
import os
import numpy as np

app = Flask(__name__)

# Create folder to save processed images
os.makedirs('static/processed', exist_ok=True)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process_image():
    if 'image' not in request.files:
        return "No file uploaded"
    
    file = request.files['image']
    file_path = os.path.join('static', file.filename)
    file.save(file_path)

    # Read image
    img = cv2.imread(file_path)
    if img is None:
        return "Error loading image"

    # Basic processing
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(img, (300, 300))
    flip_h = cv2.flip(img, 1)
    flip_v = cv2.flip(img, 0)
    rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

    # Save processed images
    gray_path = 'static/processed/gray_' + file.filename
    resized_path = 'static/processed/resized_' + file.filename
    flip_h_path = 'static/processed/flip_h_' + file.filename
    flip_v_path = 'static/processed/flip_v_' + file.filename
    rotated_path = 'static/processed/rotated_' + file.filename

    cv2.imwrite(gray_path, gray)
    cv2.imwrite(resized_path, resized)
    cv2.imwrite(flip_h_path, flip_h)
    cv2.imwrite(flip_v_path, flip_v)
    cv2.imwrite(rotated_path, rotated)

    return render_template('index.html', 
                           original=file_path,
                           gray=gray_path,
                           resized=resized_path,
                           flip_h=flip_h_path,
                           flip_v=flip_v_path,
                           rotated=rotated_path)

if __name__ == "__main__":
    app.run(debug=True)
