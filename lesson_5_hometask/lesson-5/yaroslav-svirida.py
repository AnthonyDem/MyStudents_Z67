#Task #1:
#Write a Python program to triple all numbers of a given list of integers. Use Python map.

print('Task_1')
def triple_all_numbers():
    print(list(map(lambda x: x*3,[1,2,3,4,5,6])))

triple_all_numbers()

#Task #2:
#Write a decorator which wraps functions to log function arguments and the return value on each call. Provide support for both positional and named arguments
#(your wrapper function should take both *args and **kwargs and print them both):

print('Task_2')
def decor(func):

    def another_language(*args,**kwargs):
        print('You can learn Java')
        func(*args,**kwargs)
        print('mb c++?')
    return another_language


def decor_2(func):

    def vocabulary(*args,**kwargs):
        func(*args,**kwargs)
        for a,b in kwargs.items():
            print(f'I can use {args} vocabulary in a decorator. {a} - is a key. {b} is a value')
    return vocabulary

@decor
@decor_2
def learning(*args,**kwargs):
    print(f'learning {args, kwargs}')

learning('python', a = 5, b = 6 , c = 12)


#Task #3:
#write a function that should print a list of users accepted as an argument. Write a decorator for this function that
#checks the length of the username and if it is less than 5 , the user should not be added to the list.
#To filter in the decorator, use the filter function.
print('Task_3')
def length(func):

    def filter(*args):
        S= []
        for arg in args:
            if len(arg)>= 5:
                S.append(arg)
        func(S)
    return filter

@length
def func_users(users):
    print(users)
func_users('admin','yaroslav','yura','dasha')

#Task #4:
#write a memoized decorator that caches function calls. Create a global MEMO variable of type dict. Write two functions,
#one to multiply numbers and the other to divide. Implement the decorator so that the first two function calls you see
#that they are called, then call. them two more times and make sure that the values were taken from the dictionary.
#Hint, you can check the values in the dictionary and store them using func.__name__

print('Task_4')
MEMO = {}

def decor (func):

    def wripper(*args):
        if args in MEMO:
            print(MEMO)

        else:
            func(*args)
            MEMO[func.__name__] = args
        print(MEMO)

    return wripper


@decor
def multiply (a,b):
    c = a * b



@decor
def divide (a,b):
    c = a / b



multiply(8,2)
divide(6,6)