
# class animal:
#     def eat(self):
#         print("i am eat")



# class bird(animal):      
#     def fly(self):
#         print("bird can fly")
        
# class dog(animal):
#     def bark(self):
#         print("dog can bark")
        
        
        
# class fish(animal):
#     def swim(self):
#         print("fish can swim")                
        
# b=bird()
# b.fly()  
# b.eat()          

#_________________________________super________________________________________________________________________________________________________________________________________________________________--

# class comppany:
#     def __init__(self,c_name):
#         self.c_name=c_name
#     def loc(self):
#         print("Odisha")
        
#     def getname(self):
#         return self.c_name    
                       
# class emp(comppany):    
#     def __init__(self,name,id,c_name):
#         self.name=name
#         self.id=id
#         super().__init__(c_name)
                                          
#     def work(self):
#         print("i am working")
        
#     def getname(self):
#         print(super().getname())
#         return self.name    
        
# e=emp("bikram",58,"pw") 
# e.work()
# e.loc()
# print(e.name,e.id,e.c_name)
# print(e.getname())
              
#_________________________________________MRO- method Resolution order_________________________________________________________________

class father:
    def drive(self):
        print("father can drive")
        
class mother:
    def drive(self):
        print("mother can drive")
        
        
class child(father,mother):
    def drive(self):
        super().drive()
        print("child can drive")
        
        
c=child()
c.drive()        
        
                        