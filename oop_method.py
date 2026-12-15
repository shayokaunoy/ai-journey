class Enemy:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def take_damage(self, amount):
        self.health = self.health - amount

zombie = Enemy("Zombie", 80)
boss = Enemy("Boss", 500)

zombie.take_damage(30)
print("zombie health:", zombie.health)

zombie.take_damage(30)
print("zombie health:", zombie.health)

print("boss health:", boss.health)

class Player:
    def __init__(self, name, coins):
        self.name = name
        self.coins = coins
    def add_coins(self, amount):
        self.coins = self.coins + amount
    def spend_coins(self, amount):
        if self.coins >= amount:
            self.coins = self.coins - amount
        else:
            print("Not enough coins")

p1 = Player("Shayok", 100)
p2 = Player("Pew", 500)
p3 = Player("Fiha", 100)

p1.add_coins(50)
print("Shayok's coin:", p1.coins)

p2.add_coins(20)
print("Pew's coin:", p2.coins)

p3.add_coins(-50)
print("Fiha's coin:", p3.coins)

p1.spend_coins(100)
print("Shayok spent:", p1.coins)
p1.spend_coins(80)
print("Shayok's coin left':", p1.coins)
