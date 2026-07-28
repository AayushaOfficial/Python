class Student:
    def __init__(self):
        self.__marks = 0
    def get_marks(self):
        return self.__marks
    def set_marks(self,m):
        self.__marks = m
s = Student()
s.set_marks(85)
print("Marks:",s.get_marks())


        
        
        
        

    