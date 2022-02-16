from ast import Str
from functools import wraps
from typing import List, Callable, Dict, Union

# Task #1:
#    Write a Python program to triple all numbers of a given list of integers. Use Python map.
import logging


def triple_function(numbers: List[int]) -> List[int]:
    return map(lambda x: x * 3, numbers)


numbers = [1, 2, 3, 4, 5]

print(list(triple_function(numbers)))


# Task #2:
#    Write a decorator which wraps functions to log function arguments and the return value on each call. Provide support for both positional and named arguments
#    (your wrapper function should take both *args and **kwargs and print them both):

def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        res = func(*args, **kwargs)
        print(f"The result of {func.__name__} is {res}")
        for arg in args:
            print(f"Print our Args: {arg}")
        for kwarg in kwargs:
            print(f"Print our Kwargs: {kwarg}")

    return wrapper


@logger
def check_students_score(students_score: Dict) -> List[str]:
    return list(filter(lambda key: students_score[key] >= 30, students_score))


check_students_score({'Valera': 70, 'Tim': 19, 'Dima': 30})


# Task #3:
#    write a function that should print a list of users accepted as an argument. Write a decorator for this function that
#    checks the length of the username and if it is less than 5 , the user should not be added to the list.
#    To filter in the decorator, use the filter function.

def check_len_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return list(filter(lambda name: len(name) > 5, *args))

    return wrapper


@check_len_decorator
def list_of_users(user_list: List[Str]) -> List[Str]:
    for user in range(len(user_list)):
        user_list.append(user)
    return user_list


print(list_of_users(['Valera', 'Tom', 'Alibaba', 'Scott', 'Abc', 'Dostoevsky']))

# Task #4:
#    write a memoized decorator that caches function calls. Create a global MEMO variable of type dict. Write two functions,
#    one to multiply numbers and the other to divide. Implement the decorator so that the first two function calls you see
#    that they are called, then call. them two more times and make sure that the values were taken from the dictionary.
#    Hint, you can check the values in the dictionary and store them using func.__name__

MEMO = {}


def memo_decorator(func):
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


@memo_decorator
def multiply(first_number: Union[int, float], second_number: Union[int, float]) -> Union[int, float]:
    return first_number * second_number


@memo_decorator
def divide(first_number: Union[int, float], second_number: Union[int, float]) -> Union[int, float]:
    return first_number / second_number


multiply(10, 20)
multiply(10, 20)
multiply(5, 18)
divide(10, 2)
divide(30, 6)
divide(30, 6)

print(MEMO)
