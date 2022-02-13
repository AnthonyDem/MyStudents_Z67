from datetime import date
from functools import wraps
from typing import Union

# Task №1

list_of_triples = list(map(lambda num: num * 3, [1, 4, 6, 10, 12, 23]))
print(f"{list_of_triples}")


# Task №2

def logging_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        for arg in args:
            print(f"Positional argument: {arg}")
        result_func = func(*args, **kwargs)
        if kwargs:
            for key, values in kwargs.items():
                print(f"Named argument: {key} = {values}")
        print(result_func)
        return result_func

    return wrapper


@logging_decorator
def get_name_weekday(year: int, month: int, day: int) -> str:
    input_date = date(year, month, day)
    name_weekday = input_date.strftime("%A")
    return name_weekday


result_decorator_check_length = get_name_weekday(2022, 2, 12)


# Task №3

def decorator_check_length(func):
    @wraps(func)
    def wrapper(check_list):
        new_list_users = filter(lambda values: len(values) > 4, check_list)
        func(new_list_users)

    return wrapper


@decorator_check_length
def print_list_users(list_users: list[str]) -> None:
    for item in list_users:
        print(f"{item}")


print_list_users(["Artyom", "German", "Yura", "Lena"])

# Task №4

MEMO = {}


def memoized_decorator(func):
    @wraps(func)
    def wrapper(first_argument, second_argument):
        key_dict = func.__name__ + str(first_argument) + str(second_argument)
        if MEMO.get(key_dict) is not None:
            print(f"Result from cache: {MEMO.get(key_dict)}")
            return MEMO.get(key_dict)
        else:
            MEMO[key_dict] = func(first_argument, second_argument)
            print(f"Result from func: {func(first_argument, second_argument)}")
            return func(first_argument, second_argument)

    return wrapper


@memoized_decorator
def multiply_numbers(first_argument: Union[int, float], second_argument: Union[int, float]) -> Union[int, float]:
    return first_argument * second_argument


@memoized_decorator
def divide_numbers(first_argument: Union[int, float], second_argument: Union[int, float]) -> Union[int, float]:
    return first_argument / second_argument


multiply_numbers(2, 4)
multiply_numbers(2, 4)

divide_numbers(4, 2)
divide_numbers(8, 4)
divide_numbers(8, 4)
