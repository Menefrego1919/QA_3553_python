class Vehicle:
    def move(self):
        return "Vehicle is moving"

class Car(Vehicle):
    def move(self):
        return "Car is driving"

class Bicycle(Vehicle):
    def move(self):
        return "Bicycle is riding"
car = Car()
print(car.move())
bicycle = Bicycle()
print(bicycle.move())