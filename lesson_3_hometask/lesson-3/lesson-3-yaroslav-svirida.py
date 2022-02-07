# ## Task #1:
# - ###  Find the sum of all numbers in a list
print('Task_1')
list_of_numbers = [1,2,3,4,5,6,7,8,9,10]
count = 0
for number in list_of_numbers:
    count +=number
print(count)
# ## Task #2:
#
# - ### Calculate the sum of even numbers in a list
print('Task_2')
count_of_even_numbers = 0
for number in list_of_numbers:
    if number%2 ==0:
        count_of_even_numbers +=number
print(count_of_even_numbers)


    #
# ## Task #3:
#
# # - ### loop through a tuple of mixed data type and print only integer values
print('Task_3')
tuple = (1, 'hello',45.6,55,[1,2,3])
for i in tuple:
    if type(i) == int:
        print(i)

# #
# # Task #4: Note - read about enumerate()
# #
# - ### Apply enumerate() function and print elements in a tuple
print('Task_4')
for i in enumerate(tuple):
    print(i)
# ## Task #5:
#
# - ### declare a dict, print all keys in a dictionary
print('Task_5')
dictionary = {'рука':'hand',
              'нога': 'leg'
}
keys = list(dictionary.keys())
for i in keys:
    print(i)
#
# ## Task #6:
#
print('Task_6')

# - ### print both the keys and the values together from a dictionary
for key, value in dictionary.items():
    print(key+':'+value)
# ## Task #7:
#
print('Task_7')
dict_of_fruits = {'lemon':5,
                  'orange':8,
                  'apple':10,
                  'banana':7
}
list_of_fruits = list(dict_of_fruits.keys())
list_of_quantity = list(dict_of_fruits.values())
print(list_of_fruits)
print(list_of_quantity)
count_of_fruits = 0
for i in list_of_quantity:
    count_of_fruits +=i
print(count_of_fruits)
# - ### create a dictionary with fruits names as key and quantity as value. Create a fruit list. Use a loop and an "if" statement to print out the number of fruits in the list.
#
# ## Task #8: Note - read about append()
print('Task_8')
#
# - ### Declare a variable list of names. Using a for loop and .append() method append each item with a Dr. prefix to the new list.
list_of_names = ['Yaroslav','Sasha','Alex','Max']
new_list_of_names =[]
for i in list_of_names:
    new_list_of_names.append('Dr.'+i)
print(new_list_of_names)
# ## Task #9:
#
# - ### Using list comprehension find all of the numbers from 1–1000 that are divisible by 8.
print('Task_9')
list_of_div_8 =[]
[list_of_div_8.append(i) for i in range(1,1001) if i%8==0]
print(list_of_div_8)
# ## Task #10:
#
# - ### Using while loop, if statement and str() function; iterate through the list and if there is a 100, print it with its index number. i.e.: "There is a 100 at index no: 5".
print('Task_10')
count_i = 0
while count_i !=len(list_of_div_8):

    if '100' in str(list_of_div_8[count_i]):
        print(f'There is a 100 at index no: {count_i} ')
    count_i += 1
