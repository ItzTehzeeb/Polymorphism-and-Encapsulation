class Cat:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print("I am a cat. My name is", self.name, "and I'm", self.age, "years old.")

    def sound(self):
        print("MEOW :3")

class Dog:
    
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print("I am a dog. My name is", self.name, "and I'm", self.age, "years old.")

    def sound(self):
        print("Bark")

cat1 = Cat("Mochi", 5)
dog1 = Dog("Roger", 7.5)

for animal in (cat1, dog1):
    animal.sound()
    animal.info()

