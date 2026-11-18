from typing import List

def parse_music(music_string: str) -> List[int]:
    beats = {'o': 4, 'o|': 2, '.|': 1}
    notes = music_string.split()
    return [beats[n] for n in notes]

