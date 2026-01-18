"""
Main pipeline integrating NLP parsing, object detection, and coordinate selection.
"""

from nlp_parser import parse_instruction
from object_detector import detect_pokemon
from coordinate_selector import select_attack_coordinates
from csv_writer import save_predictions_to_csv

def run_pipeline(instruction: str, model_path: str, image_path: str, 
                 image_id: str, output_csv: str):
    """
    Complete pipeline for Pokémon detection and targeting.
    
    Args:
        instruction: Natural language instruction
        model_path: Path to YOLOv8 model weights
        image_path: Path to input image
        image_id: Image identifier
        output_csv: Path to output CSV file
    """
    # Step 1: Parse instruction to extract targets and protected Pokémon
    parsed = parse_instruction(instruction)
    targets = parsed['targets']
    protected = parsed['protected']
    
    print(f"Targets: {targets}")
    print(f"Protected: {protected}")
    
    # Step 2: Run object detection
    detections = detect_pokemon(model_path, image_path)
    print(f"Detected {len(detections)} Pokémon")
    
    # Step 3: Select attack coordinates
    attack_points = select_attack_coordinates(detections, targets, protected)
    print(f"Selected {len(attack_points)} attack points")
    
    # Step 4: Save to CSV
    save_predictions_to_csv(image_id, attack_points, output_csv)
    print(f"Results saved to {output_csv}")

if __name__ == "__main__":
    # Example usage
    instruction = "Attack all Charizard and Pikachu, but avoid Bulbasaur"
    model_path = "best.pt"
    image_path = "test_image.jpg"
    image_id = "image_001"
    output_csv = "predictions.csv"
    
    run_pipeline(instruction, model_path, image_path, image_id, output_csv)
