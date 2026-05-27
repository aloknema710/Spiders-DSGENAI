class factory:
    a = "i am an attribute of factory class"
    def __init__(self,name):
        self.name = name
    def show(self):
        print(f"Hello from the {self.name} class!")

class carfactory(factory):
    b = "i am an attribute of carfactory class"
    def __init__(self,name,year):  # Overriding the hello method from the factory class
        super().__init__(name)
        self.year = year
    def show(self): 
        print(f"Hello from the {self.name} class since {self.year}!") 

# obj = carfactory().a
# print(obj)  # Accessing the attribute 'a' from the factory class through childfactory instance
# obj2 = carfactory().hello()

factory1 =  factory("mahindra  &  mahindra")
factory1.show()
carfactory1 = carfactory("mahindra",21)
carfactory1.show()