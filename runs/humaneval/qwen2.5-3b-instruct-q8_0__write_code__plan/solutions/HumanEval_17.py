from typing import List

def parse_music(music_string: str) -> List[int]:
    beats_list = []
    for note in music_string:
        if note == 'o':
            beats_list.append(4)
        elif note == 'o|':
            beats_list.append(2)
        elif note == '.|':
            beats_list.append(1)
    return beats_list
