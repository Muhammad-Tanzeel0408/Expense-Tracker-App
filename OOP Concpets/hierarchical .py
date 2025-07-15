class Vehicle:
    def fuel(self):
        print("fuel type Petrol or Diesel")


class Bike(Vehicle):
    def wheels(self):
        print("Bike has 2 wheels")


class Car(Vehicle):
    def doors(self):
        print("Car has 4 doors")


class Engine(Car):
    def start_engine(self):
        print("Engine Started")


bike = Bike()
bike.fuel()
bike.wheels()

car = Engine()
car.start_engine()
car.fuel()
car.doors()
