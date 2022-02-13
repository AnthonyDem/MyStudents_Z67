from functools import wraps
from typing import Union, List

# Task 1

print(*list(map(lambda x: x * 3, range(1, 11))))

# Task 2

def logged(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        for index in range(len(args)):
            print(f'{index+1} arg is: {args[index]}')
        count = 1
        for key, values in kwargs.items():
            print(f'{count} kwarg is: {key} = {values}')
            count += 1
        return_value = func(*args, **kwargs)
        return return_value

    return wrapper

@logged
def area_circle(pi: float, radius: Union[int, float], **kwargs) -> float:
    return pi * radius ** 2

area = area_circle(3.14, 4, color='red')
print(area)

# Task 3

def len_filter(func):
    @wraps(func)
    def wrapper(*args):
        new_lst = list(filter(lambda user: len(user) > 4, args))
        func(new_lst)

    return wrapper


@len_filter
def users(lst: List[str]) -> None:
    print(lst)


users('Denis', 'Konstantin', 'Alex', 'Michael')

# Task 4

MEMO = dict()

def memoized_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        key = str(func.__name__) + str(args)
        if key in MEMO:
            print(f'func {func.__name__}{args} in cache')
            return MEMO[key]
        else:
            value = func(*args, **kwargs)
            MEMO[key] = value
            return MEMO[key]

    return wrapper


@memoized_decorator
def multiply_numbers(number_1: Union[int, float], number_2: Union[int, float]) -> Union[int, float]:
    return number_1 * number_2

@memoized_decorator
def divide_numbers(number_1: Union[int, float], number_2: Union[int, float]) -> Union[int, float]:
    return number_1 / number_2

print(multiply_numbers(3, 4))
print(multiply_numbers(3, 4))

print(divide_numbers(15, 3))
print(divide_numbers(15, 3))
