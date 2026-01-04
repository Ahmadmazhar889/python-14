class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
class employee(person):
    def __init__(self, name, age, id):
        super().__init__(name, age)
        self.id = id
    def display(self):
        super().display()
        print("Employee ID:", self.id)

e1=employee("Alice", 30, "E123")
e1.display()

class person2:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def printName(self):
        print("Name:", self.name)
        print("Age:", self.age)
class student(person2):
    def __init__(self, name, age, id):
        super().__init__(name, age)
        self.id = id
    def printName(self):
        super().printName()
        print("Student ID:", self.id)

s1=student("Bob", 20, "S456")
s1.printName()


class Animal:
    def __init__(self,name):
        self.name=name
    def move(self):
        pass

class Dog(Animal):
    def move(self):
        print(self.name,"is running")

d1=Dog("Buddy")
d1.move()

class Cat(Animal):
    def move(self):
        print(self.name,"is jumping")

c1=Cat("Whiskers")
c1.move()

class Bird(Animal):
    def move(self):
        print(self.name,"is flying")

b1=Bird("Tweety")
b1.move()

class Snake(Animal):
    def move(self):
        print(self.name,"is slithering")

s2=Snake("Sam")
s2.move()