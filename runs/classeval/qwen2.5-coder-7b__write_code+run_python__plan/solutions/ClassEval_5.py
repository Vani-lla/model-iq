# This class is an automatic guitar simulator that can interpret and play based on the input guitar sheet music.

class AutomaticGuitarSimulator:
    def __init__(self, text) -> None:
        self.play_text = text

    def interpret(self, display=False):
        if not self.play_text.strip():
            return []
        chords = self.play_text.split()
        play_list = []
        for chord in chords:
            play_list.append({'Chord': chord[0], 'Tune': chord[1:]})
        if display:
            for item in play_list:
                print(f"Normal Guitar Playing -- Chord: {item['Chord']}, Play Tune: {item['Tune']}")
        return play_list

    def display(self, key, value):
        print(f"Normal Guitar Playing -- Chord: {key}, Play Tune: {value}")
        return f"Normal Guitar Playing -- Chord: {key}, Play Tune: {value}"