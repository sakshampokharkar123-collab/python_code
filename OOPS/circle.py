



import math

class Circle:

    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        area = math.pi * self.radius * self.radius
        return area


r = float(input("Enter the radius of circle: "))

c1 = Circle(r)

print("Area of circle =", c1.calculate_area())



