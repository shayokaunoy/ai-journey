class Battery:
    def __init__(self, name, battery):
        self.name = name
        self.battery = battery
    def use(self, amount):
        self.battery = self.battery - amount
    def charge(self, amount):
        self.battery = self.battery + amount
    def is_low(self):
        return self.battery < 20



my_phone = Battery("Iphone 15 pro", 50)

my_phone.use(40)
print("charge:", my_phone.battery)
print("low:", my_phone.is_low())
my_phone.charge(60)
print("charge:", my_phone.battery)
print("low:", my_phone.is_low())
