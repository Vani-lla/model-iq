from typing import List

def parse_music(music_string: str) -> List[int]:
    # Split the input string into individual notes
    notes = music_string.split()
    
    # Create a dictionary to map note patterns to their corresponding beat values
    note_patterns = {'o': 4, 'o|': 2, '.|': 1}
    
    # Use the dictionary to replace each note pattern with its corresponding beat value
    beat_values = [note_patterns[note] for note in notes]
    
    # Return the list of beat values
    return beat_values