"""
Unit tests for NLP parser - Member 1 deliverable
Tests different instruction styles and edge cases
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from nlp_parser import parse_instruction

def test_basic_instructions():
    """Test basic attack and protect instructions"""
    
    test_cases = [
        {
            'instruction': "Attack all Charizard and Pikachu, but avoid Bulbasaur",
            'expected_targets': ['Pikachu', 'Charizard'],
            'expected_protected': ['Bulbasaur']
        },
        {
            'instruction': "Eliminate Mewtwo, protect Pikachu",
            'expected_targets': ['Mewtwo'],
            'expected_protected': ['Pikachu']
        },
        {
            'instruction': "Neutralize all Pokémon except Bulbasaur",
            'expected_targets': [],
            'expected_protected': ['Bulbasaur']
        },
        {
            'instruction': "Destroy Charizard, Pikachu must not be harmed",
            'expected_targets': ['Charizard'],
            'expected_protected': ['Pikachu']
        },
        {
            'instruction': "Target Bulbasaur and Mewtwo, avoid Charizard",
            'expected_targets': ['Bulbasaur', 'Mewtwo'],
            'expected_protected': ['Charizard']
        }
    ]
    
    print("Testing Basic Instructions:")
    print("="*50)
    
    for i, test in enumerate(test_cases, 1):
        result = parse_instruction(test['instruction'])
        
        targets_match = set(result['targets']) == set(test['expected_targets'])
        protected_match = set(result['protected']) == set(test['expected_protected'])
        
        status = "✓ PASS" if (targets_match and protected_match) else "✗ FAIL"
        
        print(f"Test {i}: {status}")
        print(f"  Instruction: {test['instruction']}")
        print(f"  Expected Targets: {test['expected_targets']}")
        print(f"  Got Targets: {result['targets']}")
        print(f"  Expected Protected: {test['expected_protected']}")
        print(f"  Got Protected: {result['protected']}")
        print()

def test_edge_cases():
    """Test edge cases and complex instructions"""
    
    edge_cases = [
        {
            'instruction': "Attack nothing, protect everything",
            'expected_targets': [],
            'expected_protected': []
        },
        {
            'instruction': "Pikachu Charizard Bulbasaur Mewtwo",
            'expected_targets': ['Pikachu', 'Charizard', 'Bulbasaur', 'Mewtwo'],
            'expected_protected': []
        },
        {
            'instruction': "Don't attack Pikachu, don't harm Charizard",
            'expected_targets': [],
            'expected_protected': ['Pikachu', 'Charizard']
        }
    ]
    
    print("Testing Edge Cases:")
    print("="*50)
    
    for i, test in enumerate(edge_cases, 1):
        result = parse_instruction(test['instruction'])
        
        targets_match = set(result['targets']) == set(test['expected_targets'])
        protected_match = set(result['protected']) == set(test['expected_protected'])
        
        status = "✓ PASS" if (targets_match and protected_match) else "✗ FAIL"
        
        print(f"Edge Test {i}: {status}")
        print(f"  Instruction: {test['instruction']}")
        print(f"  Expected Targets: {test['expected_targets']}")
        print(f"  Got Targets: {result['targets']}")
        print(f"  Expected Protected: {test['expected_protected']}")
        print(f"  Got Protected: {result['protected']}")
        print()

def run_all_tests():
    """Run all NLP parser tests"""
    print("NLP PARSER UNIT TESTS")
    print("="*60)
    test_basic_instructions()
    test_edge_cases()
    print("="*60)
    print("All tests completed!")

if __name__ == "__main__":
    run_all_tests()