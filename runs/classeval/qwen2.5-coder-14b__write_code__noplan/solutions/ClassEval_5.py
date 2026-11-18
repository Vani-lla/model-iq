from typing import List, Dict

class AutomaticGuitarSimulator:
    def __init__(self, text) -> None:
        self.play_text = text

    def interpret(self, display=False) -> List[Dict]:
        if not self.play_text.strip():
            return []
        play_list = []
        for item in self.play_text.split():
            chord, tune = item[:-8], item[-8:]
            play_list.append({'Chord': chord, 'Tune': tune})
        if display:
            for entry in play_list:
                self.display(entry['Chord'], entry['Tune'])
        return play_list

    def display(self, key, value) -> str:
        print(f'Normal Guitar Playing -- Chord: {key}, Play Tune: {value}')
        return f'Normal Guitar Playing -- Chord: {key}, Play Tune: {value}'