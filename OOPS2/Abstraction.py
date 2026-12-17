from abc import abstractmethod,ABC
from abc import abstractmethod,ABC

class Bikram(ABC):
    @abstractmethod
    def engine(self):
        pass 
class car(Bikram):
    def engine(self):
        print("good morning ")
        
class bike(Bikram):
        def engine(self):
                print("how to car work ")    