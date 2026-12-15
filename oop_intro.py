class Player:
    health = 100
    level = 1

p1 = Player()
p2 = Player()

p2.health = 60

print("p1 health:", p1.health)
print("p2 health:", p2.health)
print("p2 level:", p2.level)

class Weapon:
    damage = 20
    bullets = 30
pistol = Weapon()
rifle = Weapon()

rifle.bullets = 35

print("pistol damage:", pistol.damage)
print("rifle damage:", rifle.damage)
print("rifle bullets:", rifle.bullets)