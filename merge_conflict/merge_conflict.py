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


print("Hello new grupp z 67")
print("I don't undenstent git help please")


def sum_function(argruturu, fjsjdf):
     res = 5
     res_2 = 4
     wtf = res * res_2


users = {"German": 25, "Denis": 22}


for i in "python":
    n = i*2
    print(n)

print("work with git ezu")

def sum_numbers(text: str) -> int:
    list_sum = text.split()
    edt_list = list(filter(lambda x: x.isdigit(), list_sum))
    int_list = list(map(lambda x: int(x), edt_list))
    summ = sum(int_list)
    return summ