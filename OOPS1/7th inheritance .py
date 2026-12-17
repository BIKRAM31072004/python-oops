# class animal:
#     def eat(self):
#         print("eating")

# class bard(animal):
#     def fly(self):
#         print("bard fly")
        
# class fish:
#     def dog (self):
#         print("fish swim")
 
 
# class dog:
#     def dog (self):
#         print("dog bark")
        
        
# s1=bard()
# s1.fly()   
# s1.eat()             
        
                
            
            
            
            
            
# single inheritance:
# class company :
#     def address (self):
#         print(" odisha")

# class emp(company):
    
#     def work(self):
#         print("software engineering")
        
# emp1=emp()
# emp1.work()
# emp1.address()         




#super()
# use child class can access parent class method                    

# class company :
#     def __init__(self,company):
#         self.company=company
        
#     def address (self):
#         print("odisha")
        
#     def getname(self):
#         return self.company    
    
        

# class emp(company):
#     def __init__(self,name,id,company):
#         self.name=name
#         self.id=id
#         super().__init__(company)
        
    
#     def work(self):
#         print("software engineering")
        
#     def getname(self):
#         print(super().getname())
#         return self.name    
     
     
        
# emp1=emp("bikram",65,"tcs")
# print(emp1.name)
# print(emp1.id)
# print(emp1.company)
# emp1.getname()
# # print(emp1.getname())








class grandfather:
    def drive(self):
        print("can drive")
    def eat(self):
        print("i can eat rice")    
        
class father(grandfather):
    def drive(self):
        print("father can drive")
    def eat(self):
        print("i can eat rice,dal")       
        
class mother(father,grandfather):
    
    def drive(self):
        super().drive()
        print("mother can drive")
                     
class son(mother):
    def drive(self):
        super().drive()
        print("son can drive")
        
o=son()
o.eat()    
o.drive()
        
        
        
            