class Shape:
    def __init__(self,length,width):
        self.length=length
        self.width=width

    def area(self):
        pass
    def perimeter(self):
        pass

class Rectangle(Shape):
    def area(self):
        return self.length * self.width
    def perimeter(self):
        return 2* (self.length+self.width)
    
class Circle(Shape):
    def area(self):
        return 3.14 * self.length **2
    def perimeter(self):
        return 2*3.14*self.length
    
rect = Rectangle(10,20)
print("Area of Rectangle:", rect.area())
print("Perimeter of Rectangle:",rect.perimeter())
circle = Circle(6,0)
print("Area of Circle:", circle.area())
print("Perimeter of Circle:", circle.perimeter())


    
        