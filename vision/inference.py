"""
Vision inference module - Member 2 deliverable
Handles model loading and batch inference
"""

from detector import detect_pokemon
import os

class PokemonDetector:
    """Pokemon detection inference class"""
    
    def __init__(self, model_path="model/best.pt"):
        """Initialize detector with model path"""
        self.model_path = model_path
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model not found: {model_path}")
    
    def detect_single(self, image_path):
        """Detect Pokemon in single image"""
        return detect_pokemon(self.model_path, image_path)
    
    def detect_batch(self, image_paths):
        """Detect Pokemon in multiple images"""
        results = {}
        for img_path in image_paths:
            try:
                results[img_path] = self.detect_single(img_path)
            except Exception as e:
                results[img_path] = {"error": str(e)}
        return results
    
    def get_model_info(self):
        """Get model information"""
        return {
            "model_path": self.model_path,
            "classes": ["Pikachu", "Charizard", "Bulbasaur", "Mewtwo"],
            "format": "YOLOv8",
            "input_size": 640
        }

if __name__ == "__main__":
    # Test the detector
    detector = PokemonDetector()
    print("Pokemon Detector Info:")
    print(detector.get_model_info())