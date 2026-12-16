class Vehicle:
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed
    def speed_up(self,amount):
        self.speed = self.speed + amount

class SportsBike(Vehicle):
    def turbo(self):
        self.speed = self.speed * 2

car = Vehicle("car", 40)
bike = SportsBike("CFMoto", 60)

car.speed_up(20)
print("car speed:", car.speed)
bike.speed_up(30)
print("bike speed:", bike.speed)
bike.turbo()
print("turbo speed:", bike.speed)