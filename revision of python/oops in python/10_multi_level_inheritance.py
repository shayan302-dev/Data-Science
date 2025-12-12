class Car:
    color = "black"
    @staticmethod
    def start():
        print("Car is started")
    
    @staticmethod
    def off():
        print("Car is off")

class Honda(Car):
    def __init__(self, brand):
        self.name = brand
    
    def carname(self):
        print(self.brand) 
        
class Civic(Honda):
    def __init__(self, type):
        self.type = type

    def cartype(self):
        print(self.type)

# car1 = Honda("Civic Rs Turbo")
# car2 = Honda("Honda City")

# car1.carname()
# car1.start()
# car1.off()
# print(car1.color)

car3 = Civic("Petrol")
car3.cartype()
print(car3.color)
car3.start()
car3.off()
