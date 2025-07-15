class Engine:
    def start_engine(self):
        print("Engine started")


class Wheels:
    def rotate(self):
        print("Wheels rotates")


class Car(Engine, Wheels):
    def drive(self):
        print("Car is driving")


car = Car()
car.start_engine()
car.rotate()
car.drive()
