class Account:
    def display(self):
        print("Inside display method")
        self._protected_method()
        self.__private_method()
    def _protected_method(self):
        print("This is a protected method")
    def __private_method(self):
        print("This is a private method")

obj = Account()
obj.display()



    
         


    

    