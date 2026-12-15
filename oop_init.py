class Weapon:
    def __init__(self, damage, bullets):
        self.damage = damage
        self.bullets = bullets

pistol = Weapon(20, 12)
rifle = Weapon(50, 30)

print("pistol damage:", pistol.damage)
print("rifle damage:", rifle.damage)
print("rifle bullets:", rifle.bullets)

class Enemy:
    def __init__(self, name, health, speed):
        self.name = name
        self.health = health
        self.speed = speed
        

zombie = Enemy("Zombie", 80, 2)
boss = Enemy("Boss", 500, 5)

print("zombie name:", zombie.name)
print("boss health:", boss.health)
print("boss speed:", boss.speed)
       