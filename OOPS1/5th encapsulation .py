# class Bank:
#     def __init__(self,name,blance):
#         self.name=name
#         self.__blance=blance   #__ private variable
        
#     def viwe(self):
#         return self.__blance
    
    
#     def deposite(self,amount):
#         self.__blance += amount
#         print(f"Amount is diposited ,blance is {self.__blance}")
        
#     def withdraw(self,with_d):
#         if with_d >self.__blance:
#             print("insifficient blance")
#             return
#         self.__blance-=with_d
#         print(f"withdraw is {self.__blance}")    
                
        
        
# s1=Bank("Bikram",520)
# print(s1.name)
# print(s1.viwe())
# s1.deposite(580)
# s1.withdraw(100055)
# # print(s1.__blance)        
        
        
        
        
        
# don't print password but update the password        
             
# class Profile:
#     def __init__(self,name,password):
#         self.name=name
#         self.__password=password
        
        
#     #setter
#     def setNewpassword(self,newpassword):
#         self.__password =newpassword
#         print(f"password id update {self.__password}")
             
        
        

# s1=Profile("name","Bikram@123")
# print(s1.name)   
# s1.setNewpassword("2545656")   
# # print(s1.password)  
        
        
        
        
# class Solution:
#     def __init__(self,name,mark):
#         self.name=name
#         self.__mark=mark
        
#     def getname(self):
#         return self.__mark   
    
    
#     def update(self,Newmark):
#         self.__mark=Newmark
#         print(f"your mark is {self.__mark}")
 
        
         
# s1=Solution("Bikram",99)
# print(s1.name)
# print(s1.getname())
# s1.update(698)
# # print(s1.mark)    
# print(s1.getname())
                        
                        
                        
                        
                        
                        
                        
                        
class Solution:
    def __init__(self,name,mark):
        self.name=name
        self.__mark=mark
        
    @property    
    def getname(self):
        
        return self.__mark   
    
    @getname.setter
    def  getname(self,Newmark):
        if not 0<=Newmark<=100:
            print("invalid mark")
            return
        self.__mark=Newmark
        print(f"your mark is {self.__mark}")
    
                
s1=Solution("Bikram",99)
print(s1.name)
print(s1.getname)
s1.getname=12
# print(s1.mark)    
print(s1.getname)
                       