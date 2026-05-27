class Student:
    def __init__(self, name, age):
        self.name = name               #self is used to target object locations
        self.age = age
    def show(self):                # instance method : works with instance of class and can modify and access instance variables
        print(f"Name: {self.name}, Age: {self.age}")
    @classmethod
    def hello(cls):
        print("Hello from the Student class!")     # class method : works with class and can modify and access class variables
    @staticmethod
    def greet():
        print("Greetings from the Student class!")  # static method : does not work with instance or class,
                                                    #can be called without creating an object    

# creating object s1 with class student
s1 = Student("Alok", 21)
# s1.name = "Alok"
s2 = Student("Alok2", 22)
# print(s1.name)  # Accessing the name attribute of the object s1
# print(s1.age)   # Accessing the age attribute of the object s1  

s1.show()  # Calling the show method of the object s1
s2.show()  # Calling the show method of the object s2

Student.hello()  # Calling the class method hello