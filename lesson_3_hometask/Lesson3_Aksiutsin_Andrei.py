# Task 1
list_1 = [1,4,5,4,65,10]
print(sum(list_1))
# Task 2
sum_even = 0
for even_nambers in list_1:
    if even_nambers % 2==0:
        sum_even +=even_nambers
print(sum_even)
# Task 3
tuple_1 = (10,'Andrei',5.4,True,12,15,'Ihar')
for tuple_2 in tuple_1:
    if type(tuple_2)==int:
        print(tuple_2)
# Task 4
for i in enumerate(tuple_1):
    print(i)

