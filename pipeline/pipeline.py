"""
Complete pipeline integration - Member 4 deliverable
Connects NLP + CV + Logic + CSV output
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'nlp'))
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'vision'))
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'logic'))

from nlp_parser import parse_instruction
from detector import detect_pokemon
from decision import select_attack_coordinates
from csv_writer import save_predictions_to_csv
from matcher import match_targets_with_detections, validate_attack_safety

class PokemonMissionPipeline:
    """Complete Pokemon mission pipeline"""
    
    def __init__(self, model_path="../vision/model/best.pt"):
        self.model_path = model_path
        
    def process_single_mission(self, instruction, image_path, image_id):
        """
        Process single mission: instruction + image -> attack coordinates
        
        Args:
            instruction: Natural language mission instruction
            image_path: Path to target image
            image_id: Unique identifier for the image
            
        Returns:
            Dict with complete mission results
        """
        
        # Step 1: Parse NLP instruction
        parsed = parse_instruction(instruction)
        targets = parsed['targets']
        protected = parsed['protected']
        
        # Step 2: Detect Pokemon in image
        detections = detect_pokemon(self.model_path, image_path)
        
        # Step 3: Match targets with detections
        matching_result = match_targets_with_detections(detections, targets, protected)
        
        # Step 4: Select attack coordinates
        attack_points = select_attack_coordinates(detections, targets, protected)
        
        # Step 5: Validate safety (no protected hits)
        safety_result = validate_attack_safety(attack_points, matching_result['matched_protected'])
        
        return {
            'image_id': image_id,
            'instruction': instruction,
            'nlp_result': parsed,
            'detections': detections,
            'matching': matching_result,
            'attack_points': attack_points,
            'safety_validation': safety_result,
            'mission_success': safety_result['is_all_safe'] and len(attack_points) > 0
        }
    
    def process_batch_missions(self, missions):
        """
        Process multiple missions
        
        Args:
            missions: List of dicts with 'instruction', 'image_path', 'image_id'
            
        Returns:
            List of mission results
        """
        
        results = []
        for mission in missions:
            try:
                result = self.process_single_mission(
                    mission['instruction'],
                    mission['image_path'], 
                    mission['image_id']
                )
                results.append(result)
            except Exception as e:
                results.append({
                    'image_id': mission['image_id'],
                    'error': str(e),
                    'mission_success': False
                })
        
        return results
    
    def generate_submission_csv(self, results, output_path="submission.csv"):
        """
        Generate submission CSV from mission results
        
        Args:
            results: List of mission results
            output_path: Path to save CSV file
        """
        
        with open(output_path, 'w', newline='') as f:
            f.write("image_id,points\n")
            
            for result in results:
                if 'error' not in result:
                    image_id = result['image_id']
                    points = result['attack_points']
                    points_str = str(points).replace("'", '"')
                    f.write(f'{image_id},"{points_str}"\n')
                else:
                    # No attack points for failed missions
                    f.write(f'{result["image_id"]},"[]"\n')
        
        print(f"Submission CSV saved: {output_path}")

def run_demo():
    """Demo the complete pipeline"""
    
    pipeline = PokemonMissionPipeline()
    
    # Demo mission
    demo_missions = [
        {
            'instruction': "Attack all Charizard and Pikachu, but avoid Bulbasaur",
            'image_path': "../uploads/img_00068_png.rf.89a7ea6967f8dc7c43762981d55175c1.jpg",
            'image_id': "demo_001"
        }
    ]
    
    print("POKEMON MISSION PIPELINE DEMO")
    print("="*50)
    
    # Process missions
    results = pipeline.process_batch_missions(demo_missions)
    
    # Show results
    for result in results:
        if 'error' not in result:
            print(f"Mission: {result['image_id']}")
            print(f"Instruction: {result['instruction']}")
            print(f"Targets: {result['nlp_result']['targets']}")
            print(f"Protected: {result['nlp_result']['protected']}")
            print(f"Detections: {len(result['detections'])}")
            print(f"Attack Points: {len(result['attack_points'])}")
            print(f"Mission Success: {result['mission_success']}")
            print(f"Safety Score: {result['safety_validation']['safety_score']:.2f}")
        else:
            print(f"Mission {result['image_id']} failed: {result['error']}")
        print()
    
    # Generate submission
    pipeline.generate_submission_csv(results)

if __name__ == "__main__":
    run_demo()