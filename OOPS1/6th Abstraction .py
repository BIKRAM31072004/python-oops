# from abc import abstractmethod ,ABC

# class vehicle(ABC):
#     @abstractmethod
#     def engine(self):
#         pass 
      
# class car(vehicle):
#     def engine(self):
#         print("how car engine work")
             
# class bike(vehicle):
#     def engine(self):
#         print("how bike engine work")        
        
        
        
        
        
        
        
        
        
        
from abc import abstractmethod ,ABC        
class payment(ABC):        
        def pay(self):
            pass
        
        

class UPI(payment):
    def pay(self):
        print("upi payment")
        
        
class card(payment):
    def pay(self):
        print("card payment")        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
         
        
        