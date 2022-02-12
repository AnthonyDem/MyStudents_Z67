# Task 1
list_1 = [1,2,4,6,4]
elements = list(map(lambda x: x*3, list_1))
print(elements)

# Task 2
def do_twice(func):
    def wrapper_do_twice(*args, **kwargs):
        abc=func(*args, **kwargs)
        print(abc)

    return wrapper_do_twice


@ do_twice
def matem(a,b):
    return a+b

matem(1,2)





