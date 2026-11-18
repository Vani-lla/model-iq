class AutomaticGuitarSimulator:
    def __init__(self, text) -> None:
        self.play_text = text

    def interpret(self, display=False):
        if not self.play_text.strip():
            return []
        play_list = []
        for chord in self.play_text.split(' '):
            if chord.strip():
                play_list.append({'Chord': chord[:2], 'Tune': chord[2:]})
        return play_list

    def display(self, key, value):
        return f'Normal Guitar Playing -- Chord: {key}, Play Tune: {value}'