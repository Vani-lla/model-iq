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
        self.current_song = None
        return True

    def switch_song(self):
        if self.current_song is not None and len(self.playlist) > 0:
            self.current_song = self.playlist[0]
            self.playlist.pop(0)
            return True
        return False

    def previous_song(self):
        if self.current_song is not None and len(self.playlist) > 0:
            if self.current_song == self.playlist[-1]:
                self.current_song = None
                return True
            else:
                self.current_song = self.playlist[-1]
                self.playlist.pop()
                return True
        return False

    def set_volume(self, volume):
        if 0 <= volume <= 100:
            self.volume = volume
            return True
        return False

    def shuffle(self):
        if len(self.playlist) > 0:
            self.playlist = self.playlist[::-1]
            return True
        return False