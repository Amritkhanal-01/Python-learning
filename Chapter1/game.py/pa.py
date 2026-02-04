class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)
        print(f"Added: {song}")

    def remove_song(self, song):
        if song in self.songs:
            self.songs.remove(song)  # Fixed: self.songs (plural)
            print(f"Removed: {song}")
        else:
            print(f"Song '{song}' not found in playlist.")

    def show_songs(self):  # Fixed: named show_songs (plural) to match call
        print(f"\nPlaylist: {self.name}")
        if not self.songs:
            print("The playlist is empty.")
        else:
            for song in self.songs:  # Fixed: Use a loop to iterate
                print(f"- {song}")

# Usage
my_playlist = Playlist("favourite")
my_playlist.add_song("tere liye")
my_playlist.add_song("Stairway to Heaven")
my_playlist.show_songs()
