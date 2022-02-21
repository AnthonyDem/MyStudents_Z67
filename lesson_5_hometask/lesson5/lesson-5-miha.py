
n = [1, 2, 3, 4, 5]
l = lambda x: x*x # создал lambda
print(l(45))
l2 = list(map(lambda x: x*2, n)) # создфл lambda with map
print(l2)

l = lambda **kvargs: { key*2: value for key, value in kvargs.items() }

print(l(a=1, b=2, c=3))
print(l(a="asd", b="rty"))
print(l(asd=7, dfg=8, rty=9))


def bread():  # my one decorator
    print("===== bread")

def vegetables(fn):
    print("~~~~~ salat \n00000 tomato")
    def mean():
        print("-----  cheese")
        print("_____ ham ")
        fn()
    return mean

#sandwich = vegetables(bread)
#sandwich()

@vegetables
def bread():
    print("===== bread")
bread()



