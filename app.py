"""
Complete Pokemon Detection & Targeting System
Uses your trained best.pt model from Google Colab
"""

from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
import os
from nlp_parser import parse_instruction
from object_detector import detect_pokemon
from coordinate_selector import select_attack_coordinates
from PIL import Image, ImageDraw
import base64
from io import BytesIO

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

os.makedirs('uploads', exist_ok=True)

MODEL_PATH = 'best.pt'  # Your trained model

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    instruction = request.form.get('instruction', '')
    
    if 'image' in request.files and request.files['image'].filename:
        file = request.files['image']
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
    else:
        filepath = 'test_image.jpg'
    
    # Parse instruction
    parsed = parse_instruction(instruction)
    
    # Detect using YOUR model
    detections = detect_pokemon(MODEL_PATH, filepath)
    
    # Select coordinates
    attack_points = select_attack_coordinates(detections, parsed['targets'], parsed['protected'])
    
    # Visualize
    img = Image.open(filepath)
    draw = ImageDraw.Draw(img)
    
    for det in detections:
        x1, y1, x2, y2 = det['bbox']
        class_name = det['class_name']
        
        if class_name in parsed['protected']:
            color = 'red'
            label = f"{class_name} (PROTECTED)"
        elif class_name in parsed['targets']:
            color = 'green'
            label = f"{class_name} (TARGET)"
        else:
            color = 'gray'
            label = class_name
        
        draw.rectangle([x1, y1, x2, y2], outline=color, width=4)
        draw.rectangle([x1, y1-25, x1+200, y1], fill=color)
        draw.text((x1+5, y1-20), label, fill='white')
    
    for x, y in attack_points:
        draw.line([x-15, y, x+15, y], fill='yellow', width=3)
        draw.line([x, y-15, x, y+15], fill='yellow', width=3)
        draw.ellipse([x-8, y-8, x+8, y+8], fill='yellow', outline='black', width=2)
    
    buffered = BytesIO()
    img.save(buffered, format="JPEG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    
    return jsonify({
        'targets': parsed['targets'],
        'protected': parsed['protected'],
        'detections': len(detections),
        'attack_points': attack_points,
        'image': img_str,
        'detection_details': [f"{det['class_name']}: {det['bbox']}" for det in detections]
    })

if __name__ == '__main__':
    if not os.path.exists(MODEL_PATH):
        print("ERROR: best.pt not found!")
        print("Place your trained best.pt file in this folder")
        exit(1)
    
    print("="*60)
    print("POKEMON DETECTION & TARGETING SYSTEM")
    print("="*60)
    print(f"Using model: {MODEL_PATH}")
    print("\nWeb App: http://localhost:5000")
    print("="*60)
    
    app.run(debug=True, port=5000)