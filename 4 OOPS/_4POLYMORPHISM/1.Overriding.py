class Bird:
    def sound(self):
        print("Generic bird sound")

class Sparrow(Bird):
    def sound(self):
        print("Sparrow chirps")

b = Sparrow()
b.sound()  # Output: Sparrow chirps
