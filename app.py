"""
Web interface for Pokemon Detection System
Updated to work with team folder structure
"""

from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
import os
import sys

# Add team module paths
sys.path.append('nlp')
sys.path.append('vision') 
sys.path.append('logic')
sys.path.append('pipeline')

from nlp_parser import parse_instruction
from detector import detect_pokemon
from decision import select_attack_coordinates
from PIL import Image, ImageDraw
import base64
from io import BytesIO

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

os.makedirs('uploads', exist_ok=True)

MODEL_PATH = 'vision/model/best.pt'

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
        # Use first available test image
        test_images = [f for f in os.listdir('uploads') if f.endswith('.jpg')]
        if test_images:
            filepath = os.path.join('uploads', test_images[0])
        else:
            return jsonify({'error': 'No test image available'})
    
    # Parse instruction
    parsed = parse_instruction(instruction)
    
    # Detect Pokemon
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
        'image': img_str
    })

if __name__ == '__main__':
    if not os.path.exists(MODEL_PATH):
        print("ERROR: Model not found!")
        print(f"Expected: {MODEL_PATH}")
        exit(1)
    
    print("="*60)
    print("POKEMON DETECTION SYSTEM - TEAM VERSION")
    print("="*60)
    print(f"Using model: {MODEL_PATH}")
    print("\nWeb App: http://localhost:5000")
    print("="*60)
    
    app.run(debug=True, port=5000)