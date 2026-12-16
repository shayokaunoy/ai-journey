class Players:
    def __init__(self, name, kills, deaths):
        self.name = name
        self.kills = kills
        self.deaths = deaths
    def add_kills(self):
        self.kills = self.kills + 1
    def kd_ratio(self):
        return self.kills/self.deaths

p1 = Players("Shayok", 9, 5)

p1.add_kills()
ratio = p1.kd_ratio()
print("ratio:", ratio)

if ratio >= 1.5:
    print("Good player")

x = p1.add_kills()
print("x:", x)

class Game:
    def __init__(self, name, total, count):
        self.name = name
        self.total = total
        self.count = count
    def add_review(self, score):
        self.total = self.total + score
        self.count = self.count + 1
    def average(self):
        return self.total/self.count

g1 = Game("GTA VI", 0, 0)

g1.add_review(9)
g1.add_review(8)
g1.add_review(10)

average = g1.average()
print("average:", average)


if average > 7:
    print("Good game")

