"""
Object detection module using fine-tuned YOLOv8 model.
Runs inference and returns Pokémon detections with bounding boxes.
"""

from ultralytics import YOLO

def detect_pokemon(model_path: str, image_path: str) -> list:
    """
    Run YOLOv8 inference on image and extract detections.
    
    Args:
        model_path: Path to trained YOLOv8 model weights (.pt file)
        image_path: Path to input image
        
    Returns:
        List of dicts with 'class_name' and 'bbox' (x1, y1, x2, y2)
    """
    # Load pre-trained model
    model = YOLO(model_path)
    
    # Run inference with lower confidence threshold
    results = model(image_path, conf=0.1, verbose=False)
    
    detections = []
    for result in results:
        boxes = result.boxes
        for box in boxes:
            # Extract bounding box coordinates (xyxy format)
            x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
            
            # Get class name
            class_id = int(box.cls[0])
            class_name = result.names[class_id]
            
            detections.append({
                'class_name': class_name.capitalize(),
                'bbox': (float(x1), float(y1), float(x2), float(y2))
            })
    
    return detections
