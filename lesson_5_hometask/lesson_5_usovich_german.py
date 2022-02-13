from functools import wraps
from typing import List, Dict, Union, Callable


def triple(numbers: List[int]) -> List[int]:
    """
    Triple every number in list
    :param numbers: List of numbers
    :return: List of tripled numbers
    """
    return list(map(lambda x: x * 3, numbers))


def logger(func) -> Callable:
    @wraps(func)
    def wrapper(*args, **kwargs) -> None:
        res = func(*args, **kwargs)
        print(f"The result of {func.__name__} is {res}")
        for arg in args:
            print(f"Arg is {arg}")
        for kwarg in kwargs:
            print(f"Kwarg is {kwarg}")
    return wrapper


@logger
def check_user_age(user_age: Dict) -> List[str]:
    """
    Whether user is full age or not
    :param user_age: Dictionary of users and their ages
    :return: List of full age users
    """
    return list(filter(lambda key: user_age[key] >= 18, user_age))


def check_user_name(name_len) -> Callable:
    def decorator(func) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> None:
            filtered_users = list(filter(lambda x: len(x) < name_len, *args))
            func(filtered_users)
        return wrapper
    return decorator


@check_user_name(name_len=5)
def print_users(accepted_users: List[str]) -> None:
    """
    Print list of accepted users
    :param accepted_users: List of accepted users
    """
    for user in accepted_users:
        print(user)


MEMO = {}


def cache(func) -> Callable:
    @wraps(func)
    def wrapper(*args, **kwargs) -> Union[int, float]:
        key = func.__name__ + str(args) + str(kwargs)
        if key not in MEMO.keys():
            res_val = func(*args, **kwargs)
            MEMO.update([(key, res_val)])
            print("Evaluate before cache")
            return res_val
        else:
            print("Use cache")
            return MEMO[key]
    return wrapper


@cache
def multiply(num_1: Union[int, float], num_2: Union[int, float]) -> Union[int, float]:
    """
    Multiplication of two numbers
    :param num_1: Multiplier
    :param num_2: Multiplier
    :return: Result of multiplication
    """
    return num_1 * num_2


@cache
def divide(num_1: Union[int, float], num_2: Union[int, float]) -> Union[int, float]:
    """
    Division of two numbers
    :param num_1: Dividend
    :param num_2: Divider
    :return: Result of division
    """
    return num_1 / num_2


ages = [12, 25, 37, 56, 78]
names = ["German", "Oleg", "Denis", "Vita"]
user_ages = {"German": 25, "Denis": 30, "Oleg": 15, "Vita": 24}

result = triple(ages)
print(result)

check_user_age(user_ages)

print_users(names)

print(multiply(1, 2))
print(divide(3, 4))

print(multiply(1, 2))
print(divide(3, 4))
