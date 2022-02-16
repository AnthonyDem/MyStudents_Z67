class SimpleMultiply:
    
    def __init__(self, first_digit, second_digit):
        self.first_digit = first_digit
        self.second_digit = second_digit
        self.method_name_result = {}
        self.for_ops = 0
        
    def multiply(self):
        result = self.first_digit * self.second_digit
        self.method_name_result["multiply"] = result
        return result

    def divide(self):
        result = self.first_digit / self.second_digit
        self.method_name_result["divide"] = result
        return result

    def __add__(self, other):
        return self.for_ops + other

    def __str__(self):
        return f"Result of last division is {self.method_name_result['divide'] if self.method_name_result.get('divide') else ''} " \
               f"and multiply is {self.method_name_result['multiply'] if self.method_name_result.get('multiply') else ''}"

    def plus(self):
        result = self.first_digit + self.second_digit
        self.method_name_result["plus"] = result
        return result

    
    
calculator = SimpleMultiply(4,5)
calculator.multiply()
print(calculator)
result = calculator + 4
print(result)

def do_twice(func):
    def wrapper_do_twice(*args, **kwargs):
        print('начало операции')
        func(*args, **kwargs)
        print('а это, результат')
    return wrapper_do_twice

@ do_twice
def matem(*args,**kwargs):
    print(args, kwargs)
matem(123)
matem(23)
