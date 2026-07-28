from abc import abstractmethod

class Shape:
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass
    class Rectangle(Shape)
    def __init__(self,length,width):
        self.length=length
        self.width=width

    def area(self):
        return self.length * self.width   
        
    def perimeter(self):
        return 2* (self.length+self.width)
    
class Circle(Shape):
    def __init__

    
    
    
