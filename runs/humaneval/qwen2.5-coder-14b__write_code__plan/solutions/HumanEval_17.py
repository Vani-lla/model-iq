from typing import List
def parse_music(music_string: str) -> List[int]:
    # Step 2: Split the input string into individual note representations
    notes = music_string.split()
    
    # Step 3: Create a dictionary to map note representations to their corresponding beat values
    note_to_beats = {
        'o': 4,
        'o|': 2,
        '.|': 1
    }
    
    # Step 4: Iterate over the split note representations and use the dictionary to convert each note to its beat value
    beats = [note_to_beats[note] for note in notes]
    
    # Step 5: Return the list of beat values
    return beats