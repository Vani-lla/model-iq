class MusicPlayer:
    def __init__(self):
        self.playlist = []
        self.current_song = None
        self.volume = 50

    def add_song(self, song):
        self.playlist.append(song)

    def remove_song(self, song):
        if song in self.playlist:
            self.playlist.remove(song)

    def play(self):
        if self.current_song is not None:
            return self.current_song
        return False

    def stop(self):
        if self.current_song is not None:
            self.current_song = None
            return True
        return False

    def switch_song(self):
        if self.current_song is not None and self.playlist:
            current_index = self.playlist.index(self.current_song)
            next_index = (current_index + 1) % len(self.playlist)
            self.current_song = self.playlist[next_index]
            return True
        return False

    def previous_song(self):
        if self.current_song is not None and self.playlist:
            current_index = self.playlist.index(self.current_song)
            prev_index = (current_index - 1) % len(self.playlist)
            self.current_song = self.playlist[prev_index]
            return True
        return False

    def set_volume(self, volume):
        if 0 <= volume <= 100:
            self.volume = volume
            return True
        return False

    def shuffle(self):
        if self.playlist:
            import random
            random.shuffle(self.playlist)
            return True
        return False