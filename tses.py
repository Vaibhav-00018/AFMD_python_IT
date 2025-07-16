class animal:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        
    def introduce(self):
        print(f"The name of animal is {self.name} and its life span is {self.age} years ")
# obj=animal()
a=input("Enter the name of animal \n")
b=input("Enter the life span of animal\n")
    
st2=animal(a,b)
st2.introduce()

    