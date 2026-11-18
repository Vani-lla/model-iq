class AutomaticGuitarSimulator:
    def __init__(self, text) -> None:
        self.play_text = text

    def interpret(self, display=False):
        if not self.play_text.strip():
            return []
        play_list = []
        for chord, tune in self.play_text.split(' -- '):
            play_list.append({'Chord': chord, 'Tune': tune})
        return play_list

    def display(self, key, value):
        return f'Normal Guitar Playing -- Chord: {key}, Play Tune: {value}'