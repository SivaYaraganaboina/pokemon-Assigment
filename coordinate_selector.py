"""
Coordinate selection logic for targeting Pokémon.
Selects attack points while respecting protection rules.
"""

def select_attack_coordinates(detections: list, targets: list, protected: list) -> list:
    """
    Select one attack coordinate per target Pokémon, avoiding protected ones.
    
    Args:
        detections: List of detection dicts with 'class_name' and 'bbox'
        targets: List of target Pokémon class names
        protected: List of protected Pokémon class names
        
    Returns:
        List of (x, y) tuples representing attack coordinates
    """
    attack_points = []
    
    for detection in detections:
        class_name = detection['class_name']
        
        # Skip if not a target or if protected
        if class_name not in targets or class_name in protected:
            continue
        
        # Calculate center point of bounding box
        x1, y1, x2, y2 = detection['bbox']
        center_x = (x1 + x2) / 2
        center_y = (y1 + y2) / 2
        
        attack_points.append((round(center_x, 1), round(center_y, 1)))
    
    return attack_points
