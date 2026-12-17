class student:
    def __init__(self,name,roll_no,mark):
        self.name=name
        self.roll_no=roll_no
        self.mark=mark
        
    def comment(self):
        print("hello boy")   
        
    def details(self):
        print(f"name is {self.name}")
        print(f"Roll no is {self.roll_no}")
        print(f"mark is {self.mark}")     
        
s1=student("bikram",14,96)     
s1.mark=65   
print(s1.name,s1.roll_no,s1.mark)
s1.comment()
s1.details()


s2=student("swain",54,87)
s2.details()