from typing import List

def parse_music(music_string: str) -> List[int]:
    notes_beats = {'o': 4, 'o|': 2, '.|': 1}
    music_list = music_string.split()
    result = []
    for note in music_list:
        if note in notes_beats:
            result.append(notes_beats[note])
    return result
