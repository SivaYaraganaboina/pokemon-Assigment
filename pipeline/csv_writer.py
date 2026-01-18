"""
CSV output module for saving predictions in competition format.
"""

import csv
import json

def save_predictions_to_csv(image_id: str, attack_points: list, output_path: str):
    """
    Save attack coordinates to CSV in required format.
    
    Args:
        image_id: Image identifier (e.g., 'image_001')
        attack_points: List of (x, y) tuples
        output_path: Path to output CSV file
    """
    # Convert points to required string format: "[[x1, y1], [x2, y2]]"
    points_str = json.dumps(attack_points)
    
    # Write to CSV
    with open(output_path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['image_id', 'points'])
        writer.writerow([image_id, points_str])
