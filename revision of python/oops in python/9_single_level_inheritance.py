class Car:
    color = "black"
    @staticmethod
    def start():
        print("Car is started")
    
    @staticmethod
    def off():
        print("Car is off")

class HondaCar(Car):
    def __init__(self, name):
        self.name = name
    
    def carname(self):
        print(self.name) 
        

car1 = HondaCar("Civic Rs Turbo")
car2 = HondaCar("Honda City")

car1.carname()
car1.start()
car1.off()
print(car1.color)
