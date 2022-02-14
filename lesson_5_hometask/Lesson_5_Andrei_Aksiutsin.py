# Task 1
from functools import wraps

list_1 = [1,2,4,6,4]
elements = list(map(lambda x: x*3, list_1))
print(elements)

# Task 2
def do_twice(func):
    def wrapper_do_twice(*args, **kwargs):
        print('начало операции')
        func(*args, **kwargs)
        print('а это, результат')
    return wrapper_do_twice

@ do_twice
def matem(*args,**kwargs):
    print(args, kwargs)

matem('asd',9, abc = 'privet')

# Task 3
def decor (func):
    def wrapper(*args,**kwargs):
        print(args,kwargs)
        func(*args,**kwargs)
        for i in func:

            if len(i) >= 5:

                return True
            else:
                return False


@decor
def name(*args):
    print(args)
name('Andrei','Den','Kristsina','Ihar','Artem')





