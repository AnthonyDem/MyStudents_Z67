#task1
list_of_numbers = list(map(lambda x: x * 5, [4, 15, 28, 35]))
print(list_of_numbers)

#task2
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


#task3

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


print_list_users(['Kris,'Anthony,'Ksusha,'Nika'])






