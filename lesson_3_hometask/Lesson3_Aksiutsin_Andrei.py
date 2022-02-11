# Task 1
list_1 = [1, 4, 5, 4, 65, 10]
print(sum(list_1))
# Task 2
sum_even = 0
for even_nambers in list_1:
    if even_nambers % 2 == 0:
        sum_even += even_nambers
print(sum_even)
# Task 3
tuple_1 = (10, 'Andrei', 5.4, True, 12, 15, 'Ihar')
for tuple_2 in tuple_1:
    if type(tuple_2) == int:
        print(tuple_2)
# Task 4
for i in enumerate(tuple_1):
    print(i)

# Task 5
number_phone = {'Andrei': 80291053932,
                'Artem': 80291448955,
                'Gleb': 80291009934,
                'Kristsina': 80294567890, }
print(number_phone.keys())

# Task 6
print(number_phone)

# Task 7
fruits = {'Orange': 25, 'Apple': 48, 'Banans': 35, 'Ananas': 7}
fruits_list = ['Orange', 'Apple', 'Banans', 'Ananas']
for fruit_list in fruits_list:
    if fruit_list in fruits:
        print(fruit_list, fruits.get(fruit_list))
# Task 8


