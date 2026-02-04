class Playlist:
    def __init__(self,name):
        self.name=name
        self.songs=[]
    def add_song(self,song):
        self.songs.append(song)
        print(f"added : {song}")
    def remove_song(self,song):
        if song in self.songs:
         self.songs.remove(song)  
         print(f"removed : {song}")
    def show_songs(self):
       print(f"Playlist {self.name}") 
       for song in self.songs:
          print(f"{song}")
my_playlist= Playlist("favourite")
my_playlist.add_song("tere liye")
my_playlist.add_song("Rideway to heaven")
my_playlist.remove_song("tere liye")
my_playlist.show_songs()
