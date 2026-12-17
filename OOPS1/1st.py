class Car:
    #variable
    brand="toyota"
    wheels=4
    
    
    def accelerate(self):
        print("accelerate")
    def brake(self):
        print("brake")   
        
car1=Car()
car1.brand='honda'
print(car1.brand)  
print(car1.wheels)
car1.accelerate()
car1.brake()       



car2=Car()

print(Car.brand)  
print(Car.wheels)
car2.accelerate()
car2.brake()