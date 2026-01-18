"""
Matcher module - Member 3 deliverable
Matches NLP output with CV detections
"""

def match_targets_with_detections(detections, targets, protected):
    """
    Match target species with detected Pokemon
    
    Args:
        detections: List of detection dicts from CV
        targets: List of target species from NLP
        protected: List of protected species from NLP
    
    Returns:
        Dict with matched targets and protected Pokemon
    """
    
    matched_targets = []
    matched_protected = []
    unmatched_detections = []
    
    for detection in detections:
        class_name = detection['class_name']
        
        if class_name in targets:
            matched_targets.append(detection)
        elif class_name in protected:
            matched_protected.append(detection)
        else:
            unmatched_detections.append(detection)
    
    return {
        'matched_targets': matched_targets,
        'matched_protected': matched_protected,
        'unmatched': unmatched_detections,
        'stats': {
            'total_detections': len(detections),
            'targets_found': len(matched_targets),
            'protected_found': len(matched_protected),
            'unmatched_found': len(unmatched_detections)
        }
    }

def validate_attack_safety(attack_points, protected_detections, safety_margin=10):
    """
    Validate that attack points don't hit protected Pokemon
    
    Args:
        attack_points: List of [x, y] coordinates
        protected_detections: List of protected Pokemon detections
        safety_margin: Minimum distance from protected Pokemon
    
    Returns:
        Dict with validation results
    """
    
    safe_points = []
    unsafe_points = []
    
    for point in attack_points:
        x, y = point
        is_safe = True
        
        for protected in protected_detections:
            px1, py1, px2, py2 = protected['bbox']
            
            # Check if point is inside protected bbox with margin
            if (px1 - safety_margin <= x <= px2 + safety_margin and 
                py1 - safety_margin <= y <= py2 + safety_margin):
                is_safe = False
                break
        
        if is_safe:
            safe_points.append(point)
        else:
            unsafe_points.append(point)
    
    return {
        'safe_points': safe_points,
        'unsafe_points': unsafe_points,
        'is_all_safe': len(unsafe_points) == 0,
        'safety_score': len(safe_points) / len(attack_points) if attack_points else 1.0
    }

if __name__ == "__main__":
    # Test matching logic
    test_detections = [
        {'class_name': 'Pikachu', 'bbox': [100, 100, 200, 200]},
        {'class_name': 'Charizard', 'bbox': [300, 300, 400, 400]},
        {'class_name': 'Bulbasaur', 'bbox': [500, 500, 600, 600]}
    ]
    
    test_targets = ['Pikachu', 'Charizard']
    test_protected = ['Bulbasaur']
    
    result = match_targets_with_detections(test_detections, test_targets, test_protected)
    print("Matching Test Results:")
    print(f"Targets found: {len(result['matched_targets'])}")
    print(f"Protected found: {len(result['matched_protected'])}")
    print(f"Stats: {result['stats']}")