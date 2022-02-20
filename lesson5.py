from functools import wraps
#Task2( write a function that takes a list of numbers as an argument,
# the function must return a list where each element is squared. Use map and lambda function)

new_list = list(map(lambda x:x*x,[1,2,3,4]))
print(new_list)




# #Task3 (Write a filter_list function which take a list of strings as an argument and filter it by condition
#length of the string should more than 6)


mes = ["something", "i", "shouldn't", "do"]
with_flt = list(filter(lambda x: len(x)>6, mes))
print(with_flt)

#Task1 (create a logged decarator which will  print "Called" and name of function which was called,
#to get name of fuction you can use .__name__ cunstruction)
from functools import wraps
from typing import List


def logged(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        func(*args, **kwargs)
        print(f'called {func.__name__}')
    return wrapper

@logged
def name(lst):
    """ print your name """
    for i in lst:
        print(f'your name is {i}')
    """ print your name """

list1 = ['kseniya', 'natasha', 'vanya']
list2 = ['konon', 'solonovich', 'kashuba']

name(list1)
name(list2)
print(help(name))

#Task4
#write a memoized decorator that caches function calls. Create a global MEMO variable of type dict. Write two functions,
#one to multiply numbers and the other to divide. Implement the decorator so that the first two function calls you see
#that they are called, then call. them two more times and make sure that the values were taken from the dictionary.
#Hint, you can check the values in the dictionary and store them using func.__name__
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
def multiply(a, b):
    return a*b


@memoized_decorator
def divide(a,b):
    return a/b

print(multiply(3, 4))
print(multiply(3, 4))

print(divide(15, 3))
print(divide(15, 3))





