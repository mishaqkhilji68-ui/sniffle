class ferrari:
    def fuel_type(self):
        print("petrol")
    def max_speed(self):
        print("max speed 350")
class bmw:
    def fuel_type(self):
        print("diesel")
    def max_speed(self):
        print("max speed 240")
fer=ferrari()
boomer=bmw()
for car in (fer,boomer):
    car.fuel_type()
    car.max_speed()