"""
NLP Parser for extracting target and protected Pokémon from instructions.
Uses rule-based keyword matching with negation handling.
"""

def parse_instruction(instruction: str) -> dict:
    """
    Extract target and protected Pokémon species from natural language instruction.
    
    Args:
        instruction: Free-form text instruction
        
    Returns:
        dict with 'targets' and 'protected' lists
    """
    instruction_lower = instruction.lower()
    pokemon_classes = ['pikachu', 'charizard', 'bulbasaur', 'mewtwo']
    
    targets = []
    protected = []
    
    # Keywords indicating protection/avoidance
    protect_keywords = ['avoid', 'protect', 'don\'t', 'not', 'except', 'excluding', 'spare']
    
    for pokemon in pokemon_classes:
        if pokemon in instruction_lower:
            # Check if pokemon appears in a protected context
            is_protected = False
            for keyword in protect_keywords:
                # Look for patterns like "avoid pikachu" or "not bulbasaur"
                if f"{keyword} {pokemon}" in instruction_lower or f"{pokemon} {keyword}" in instruction_lower:
                    is_protected = True
                    break
            
            if is_protected:
                protected.append(pokemon.capitalize())
            else:
                targets.append(pokemon.capitalize())
    
    return {'targets': targets, 'protected': protected}
