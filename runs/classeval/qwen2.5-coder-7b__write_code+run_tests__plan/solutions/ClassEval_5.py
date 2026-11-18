class AutomaticGuitarSimulator:
    def __init__(self, text) -> None:
        self.play_text = text

    def interpret(self, display=False):
        if not self.play_text.strip():
            return []
        chords = self.play_text.split()
        play_list = [{'Chord': chord[:2], 'Tune': chord[2:]} for chord in chords]
        if display:
            for chord in play_list:
                print(f'Normal Guitar Playing -- Chord: {chord['Chord']}, Play Tune: {chord['Tune']}')
        return play_list

    def display(self, key, value):
        return f'Normal Guitar Playing -- Chord: {key}, Play Tune: {value}'