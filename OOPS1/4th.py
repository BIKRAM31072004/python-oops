# class Emp:
#     def __init__(self,id,name):
#         self.id=id
#         self.name=name
#         self.company="physic wallah"
#         self.location="odisha"
        
        
#     def detals(self):
#         print(f"id is {self.id}")  
#         print(f"name is{self.name}") 
#         print(f"company is {self.company}")   
#         print(f"location is {self.location}")  
        

# s1=Emp(12,"bikram")
# # print(s1.id)
# # print(s1.name)
# # print(s1.company)
# # print(s1.location)
# s1.detals()


# s2=Emp(13,"swain")
# s2.detals()



# class BankAccount:
#     def __init__(self,id,name):
#         self.id=id
#         self.name=name
#         self.balance=0
        
#     def printblance(self):
#         print(f"your blance is {self.balance}")
        
# m1=BankAccount(745,"bikram")
# m1.balance=1000000
# m1.printblance()
            



class rightangel:
    def __init__(self,length,breath):
        self.length=length
        self.breath=breath
    def area(self):
        return self.length*self.breath
    def perimeter(self):
        return 2*(self.length+self.breath)
    
    
s1=rightangel(23,24)
print(s1.area())  
print(s1.perimeter())
        
        
                
    