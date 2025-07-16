# OOPs --> Object Oriented Programming Paradigm

# class is a blueprint for an object
# object is an instance of a class, it is usually inspired from a real life entity
# of similar type

class Student:
    #constructor
    def _init_(self, name, marks):#############constructor is used to replace the standard process of calling function in objects multiple time
        self.name = name
        self.marks = marks
    def introduce(self):
        print(f"Hello my name is {self.name} and I scored {self.marks} marks.")        

st1 = Student("Jayesh", 49)
st2 = Student("Ronita", 49)

# st1.name = "Jayesh"
# st1.marks = 49

# print(f"Hello my name is {st1.name} and I scored {st1.marks} marks.")
# print(f"Hello my name is {st2.name} and I scored {st2.marks} marks.")
st1.introduce()
st2.introduce()


########################INHERITANCE################################
