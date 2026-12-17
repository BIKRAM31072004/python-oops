# bank system

# class passbook:
#     def __init__(self,name,blance):
#         self.name=name
#         self.__blance=blance
#     # getter    
#     def getblance(self):
#         return self.__blance    
    
#     def deposite (self,b_deposite):
#         self.__blance+=b_deposite
#         print(f"your amount {b_deposite} deposity successfuly ")
#         print(f"your total blance is {self.__blance}")
        
#     def withdral(self,b_withdral):   
#         if b_withdral>self.__blance:
#             print("insufficent blance")
#             return
            
            
#         self.__blance-=b_withdral    
#         print(f"your amount {b_withdral} withdraw successfuly ")
#         print(f"your total blance is {self.__blance}")
        
# p=passbook("bikram",45)       
# print(p.name)
# # print(p.__blance) 
# print(p.getblance())
# p.deposite(2000)
# p.withdral(20003)
        
        
        
        
        

# # forget passwprd 
# class profile:
#     def __init__(self,name,password): 
#         self.name=name
#         self.__password=password
        
        
#     def forget_password(self,new_password):
#         self.__password=new_password
#         print(new_password)

# p=profile("Bikram",258964)
# print(p.name) 
# p.forget_password(5845665)      
            
        
              
              
              
              
              
              
              
              
              
class Bikram:
    def __init__(self,name,mark):
        self.name=name
        self.__mark=mark
    @property                            # call dont use function
    def s_mark(self):
        return self.__mark
    @s_mark.setter
    def s_marks(self,new_mark):
        self.__mark=  new_mark         

b=Bikram("bikram",85)        # 
print(b.name) 
print(b.s_mark)              # call dont use function                             

b.s_marks=98
print(b.s_mark)



#------------------------------------Abstraction ----------------------------------------------------

