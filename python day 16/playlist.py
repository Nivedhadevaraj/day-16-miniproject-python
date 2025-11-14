class PlaylistIterator:
    def __init__(self, songs):
        self.songs = songs
        self.index = 0   

    def __iter__(self):
        return self

    def __next__(self):
        if not self.songs:
            raise StopIteration("No songs in playlist")
        song = self.songs[self.index]
        self.index += 1
        if self.index >= len(self.songs):
            self.index = 0

        return song
    def previous(self):
        if not self.songs:
            raise StopIteration("No songs in playlist")
        self.index -= 1
        if self.index < 0:
            self.index = len(self.songs) - 1

        return self.songs[self.index]

playlist = ["Song A", "Song B", "Song C"]
player = PlaylistIterator(playlist)

print(next(player))   
print(next(player))   
print(next(player))   
print(next(player))   

print(player.previous()) 
print(player.previous()) 

