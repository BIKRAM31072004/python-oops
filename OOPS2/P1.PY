# class car:
#     brand="toyata"
#     wheels = 4
    
#     def accelerate(self):
#         print("accelerate")
        
#     def brake(self):
#         print("braak")    
        
# car1=car()
# print(car1.brand)  
# print(car1.wheels)  
# car1.accelerate()
# car1.brake()    
    


# car2=car()
# car2.brand="honda"
# print(car2.brand)  
# print(car2.wheels)  
# car2.accelerate()
# car2.brake()     

#_____________________________________________________________________________________________________________________________________________________________________________



# class Student:
#     def __init__(self,name,age,mark):
#         self.name=name
#         self.age=age
#         self.mark=mark
#     def bik(self):
#         print("good morning")
        
#     def det(self):
#         print(f"name is{self.name}")
#         print(f"name is{self.age}")
#         print(f"name is{self.mark}")    
        
        
# st=Student("Bikram",54,100)
# print(st.name)
# st.age=120
# print(st.age)
# print(st.mark)  

# st.bik() 

# st.det()    
        
      
      
      
      


class employee:
    def __init__ (self ,name,id):
        self.name=name
        self.id=id
        self.companyname="PW"
        self.location="bangalore"
        
        
e=employee("Bikram",1234)
print(e.name)
print(e.id)
print(e.companyname)
e.location="odisha"
print(e.location)

    
        

       