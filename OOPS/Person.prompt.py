#simple person class
class Person:
    dept = "comp"
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getAge(self):
        return self.age    

p1 = Person("saksham", 67)        
p_name = p1.name
print("Name = ", p_name)
p_age = p1.age
print("Age = ", p_age)

p_dept = p1.dept
print("Dept = ", p_dept)