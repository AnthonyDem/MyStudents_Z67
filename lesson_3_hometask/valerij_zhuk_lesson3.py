## Task #1:
###  Find the sum of all numbers in a list

numbers = [123, 45, 78, 90, 2, 45]
number_sum = 0
for number in numbers:
    number_sum += number
print(number_sum)
print(sum(numbers), "\n")

## Task #2:
### Calculate the sum of even numbers in a list

numbers2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
number_sum_even = 0
for number in numbers2:
    if number % 2 == 0:
        number_sum_even += number
print(number_sum_even, "\n")

## Task #3:
### loop through a tuple of mixed data type and print only integer values

sample_tuple = (17, 'hello', 25, '%%%%', 'seven', 1, 2, 3, 1000)
sample_tuple_int_sum = 0
for s in range(len(sample_tuple)):
    if type(sample_tuple[s]) == int:
        print(sample_tuple[s])

## Task #4: Note - read about enumerate()
### Apply enumerate() function and print elements in a tuple

for count, value in enumerate(sample_tuple):
    print(count+1, value)

## Task #5:
### declare a dict, print all keys in a dictionary

names = {'Valerij': 'Zhuk', 'Leo': 'Tolstoy', 'Elon': 'Musk'}
for key, value in names.items():
    print(key)
print(names.keys(), "\n")

## Task #6:
### print both the keys and the values together from a dictionary
for key, value in names.items():
    print(key, value)
print(names.keys(), names.values())

## Task #7:
### create a dictionary with fruit names as key and quantity as value. Create a fruit list. Use a loop and an "if" statement to print out the number of fruits in the list.

fruits = {'apple': 10, 'banana': 25, 'Orange': 100, 'PEACH': 70}
fruits_list = ['APPLE', 'BaNaNa', 'Peach']
fruits_lower = {k.lower(): v for k, v in fruits.items()}
fruits_list_lower = [n.lower() for n in fruits_list]

fruits_sum = 0
for key in fruits_lower:
    if key in fruits_list_lower:
        print(fruits_lower[key])
        fruits_sum += fruits_lower[key]
print(fruits_sum)

## Task #8: Note - read about append()
### Declare a variable list of names. Using a for loop and .append() method append each item with a Dr. prefix to the new list.

names = ['Zhuk', 'Dorian', 'House', 'Cox']
dr = 'Dr.'
names_dr = []
for name in names:
    names_dr.append(dr + name)
print(names_dr, "\n")

## Task #9:
### Using list comprehension find all of the numbers from 1–1000 that are divisible by 8.

div_8_list = [n for n in range(1001) if n % 8 == 0]
print(div_8_list, "\n")


## Task #10:
### Using while loop, if statement and str() function; iterate through the list and if there is a 100, print it with its index number. i.e.: "There is a 100 at index no: 5".
list_one = ['Hello', 'Minsk', 25, 234, 0, 12, 100, 78, 100]
if list_one:
    index = 0
    while index <= len(list_one):
        if list_one[index] == 100:
            print(f"There is a {str(list_one[index])} at index no: {index}")
            break
        index += 1