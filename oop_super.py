class Vehicle:
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed
class SportsBike(Vehicle):
    def __init__(self, name, speed, gear):
        super().__init__(name, speed)
        self.gear = gear
    def gear_up(self):
        self.gear = self.gear + 1

bike = SportsBike("CFMoto", 60, 1)
bike.gear_up()

print("name", bike.name)
print("speed", bike.speed)
print("gear:", bike.gear)
