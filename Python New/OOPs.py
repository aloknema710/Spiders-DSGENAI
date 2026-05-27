class Animal:
    ''' This is a class named Animal.'''
    animalname = 'lion'

    def makesound(self):
        print("Roar!")

class first:
    ''' This is a class named first.'''
    name = "Alok"

    def __init__(self, name): # Constructor method
        self.name = name

    def display(self):       # Display method to print the name
        print(f"Name: {self.name}")

'''to print attributes/variables of a class'''
print(Animal().animalname)  # Accessing class variable
Animal().makesound()         # Calling class method

elephant = Animal()  # Creating an instance/object of the Animal class
elephant.makesound()  # Calling the makesound method on the instance