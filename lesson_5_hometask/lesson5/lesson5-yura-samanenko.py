from functools import wraps
from typing import List, Union
# Задание 1
print("Задание 1")
def func1(num1: List[int]) -> List[int]:
    return num1 * 3
num = map(func1, [2, 4, 5])
print(list(num))

# Задание 1(Вариант 2)
print("Задание 1(Вариант 2)")
numbers = [2, 4, 5]
b = map(lambda x: x * 3, numbers)
print(list(b))

# Задание 2
print("Задание 2")
def decartor(func):
    def printin(*args,**kwargs):
        print("start ----------------------------------")
        func(*args,**kwargs)
        print("finish ---------------------------------")
    return printin
@decartor
def arg(*args):
        print(*args)

spisok = (2,4,"age")
slovar = {"guys1" : 20, "guys2" : 30}
arg(spisok)
arg(slovar)

# Задание 3
print("Задание 3")
def users(len_names):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            filter_user = list(filter(lambda x: len(x) > len_names, *args, **kwargs))
            func(filter_user)
            print("Добавленные имена")
        return wrapper
    return decorator

@users(len_names=5)
def print_users(added_names: List[str]):
    for user in added_names:
        print(user)

names = ["yura", "vladislav", "maksim"]
print_users(names)

# Задание 4
print("Задание 4")
MEMO = {}
def memo(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        key = str(func.__name__) + str(args)
        if key in MEMO:
            print(f'Функция {func.__name__}{args}')
            return MEMO[key]
        else:
            value = func(*args, **kwargs)
            MEMO[key] = value
            return MEMO[key]
    return wrapper

@memo
def multiplicat(number: Union[int, float], number_2: Union[int, float]) -> Union[int, float]:
    return number * number_2

@memo
def division(number: Union[int, float], number_2: Union[int, float]) -> Union[int, float]:
    return number / number_2

multiplicat(1, 3)
division(4, 6)
print(MEMO)