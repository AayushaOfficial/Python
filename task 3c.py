from abc import ABC,abstractmethod

class Shape:
    @abstractmethod
    def perimeter(self):
         pass

class Square(Shape):
    def __init__(self,side_length):
          self.side_length = side_length

    def perimeter(self):
         return 4* self.side_length
    
square = Square(5)
print("perimeter of square:",square.perimeter())
     
          

       
