class Calculator:
    def add(self, a, b=0, c=0):
        return a+b+c
calc = Calculator()
print("Addition of one number:",calc.add(5))
print("Addition of two numbers",calc.add(5,6))
print("Addition of three numbers",calc.add(5,6,10))


