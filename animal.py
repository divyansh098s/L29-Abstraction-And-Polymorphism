from abc import ABC , abstractmethod
class Animal(ABC) :
    def move(self) :
        pass
class Human(Animal) :
    def move(self) :
        print("I Can Walk And Run")

class Kangaroo(Animal) :
    def move(self) : 
        print("I Can Hop From Place To Place")

class Dog(Animal) :
    def move(self) :
        print("I Can Walk On Four Legs")

class Penguin(Animal) :
    def move(self) : 
        print("I Can Walk On Two Legs")
R = Human()
R.move()

H = Kangaroo()
H.move()

R = Dog()
R.move()

K = Penguin()
K.move()