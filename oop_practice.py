class Playlist:
    def __init__(self, name, minutes, songs):
        self.name = name
        self.minutes = minutes
        self.songs = songs
    def add_song(self, length):
        self.minutes = self.minutes + length
        self.songs = self.songs + 1
    def average(self):
        return self.minutes/self.songs

my_list = Playlist("Night Drive", 0, 0)
my_list.add_song(4)
my_list.add_song(3)
my_list.add_song(5)

avg = my_list.average()
print("average:", avg)
print(my_list.minutes, my_list.songs)


