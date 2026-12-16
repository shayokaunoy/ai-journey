class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health
    def take_damage(self, amount):
        self.health = self.health - amount

class Mage(Character):
    def __init__(self, name, health, mana):
        super().__init__(name, health)
        self.mana = mana
    def cast_spell(self, cost):
        self.mana = self.mana - cost

mage = Mage("Merlin", 100, 50)

mage.take_damage(30)
mage.cast_spell(20)

print("mage name:", mage.name)
print("health:", mage.health)
print("mana:", mage.mana)