class Animal:
    def speaks(self):
        print("Animal Speaks")


class Dog(Animal):
    def barks(self):
        print("bark")


class puppy(Dog):

    def plays(self):
        print("puppy plays")


pup = puppy()
pup.speaks()  # Inherited from Animal
pup.barks()
pup.plays()   # Specific to puppy
