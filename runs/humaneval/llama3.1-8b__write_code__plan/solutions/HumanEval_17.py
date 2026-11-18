from typing import List

def parse_music(music_string: str) -> List[int]:
    # Split the input string into individual notes
    notes = music_string.split()
    # Create a dictionary to map note types to their corresponding beat durations
    note_durations = {'o': 4, 'o|': 2, '.|': 1}
    # Iterate over the individual notes and extract their beat durations
    beat_durations = [note_durations[note] for note in notes]
    # Return the list of beat durations
    return beat_durations
