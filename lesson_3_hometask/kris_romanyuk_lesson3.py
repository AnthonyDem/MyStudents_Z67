 #task1
list_of_numbers = [13, 25, 57, 64, 85, 99]
sum_of_numbers = 0
for num in list_of_numbers:
    sum_of_numbers += num
    print(f'Sum of all numbers in a list={sum_of_numbers}')

 #task2
list_of_numbers = [13, 25, 57, 64, 85, 99]
sum_of_numbers = 0

for num in list_of_numbers:
    if num % 2 == 0:
        sum_of_even_numbers += num

    print(f'Sum of all even numbers in a list={sum_of_numbers}')

 #task3
mixed_data_tuple = ('John', 12, 'Silver', 12.5, 144, 'generation')
tuple_of_integers()
for item in mixed_data_tuple:
    if isinsistance(item, int):
        tuple_of_integers += (item,)

        print(tuple_of_integers)

 #task4
 for item in enumerate(mixed_data_tuple):
     print(item)

  #task5
players = dict(Ivanov = 2872, Popov = 3541, Sidorov =5780 )
print(players.keys())

for keys in players.keys():
    print(keys)

 #task6

 for keys, values in players.items():
     print(keys, values)











