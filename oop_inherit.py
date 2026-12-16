class Enemy:
    def __init__(self, name, health):
        self.name = name
        self.health = health
    def take_damage(self, amount):
        self.health = self.health - amount

class Boss(Enemy):
    def heal(self, amount):
        self.health = self.health + amount

zombie = Enemy("Zombie", 80)
boss = Boss("Dragon", 500)

zombie.take_damage(30)
print("zombie:", zombie.health)

boss.take_damage(100)
print("boss:", boss.health)

boss.heal(50)
print("boss:", boss.health)
zombie.heal(10)