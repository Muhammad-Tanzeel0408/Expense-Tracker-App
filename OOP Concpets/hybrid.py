class Animal:
    def sound(self):
        print("Some sounds")


class Dog(Animal):
    def bark(self):
        print("Dog barks")


class Cat(Animal):
    def mewos(self):
        print("Cat meows")


class Pet(Cat, Dog):
    def play(self):
        print("Pet plays")


pet = Pet()

pet.sound()
pet.bark()
pet.mewos()
pet.play()
