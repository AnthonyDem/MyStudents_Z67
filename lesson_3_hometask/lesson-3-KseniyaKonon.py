#TASK1 (Find the sum of all numbers in a list)
name = [41, 5, 22, 18, 46, 19]
for n in name:
    print(n) #просто для наглядности вывожу
print('Сумма значений =', sum(name))

#Task2 (Calculate the sum of even numbers in a list)
name = [41, 5, 22, 18, 46, 19]
name1 = 0
for num in name:
    if num %2 == 0:
        name1 += num
print(f' Сумма элементов =', {name1})

#Task3 (loop through a tuple of mixed data type and print only integer values)
lst = ('cat', 45, 12.2, 'name', 24)
lst1 = ()
for n in lst:
    if isinstance(n, int):
        lst1 += (n,)
print(lst1)

#Task4 (Apply enumerate() function and print elements in a tuple)
lst = ('cat', 45, 12.2, 'name', 24)
for n in enumerate(lst, 1): #счётчик начинается с 1
    print(n)

#Task5 (declare a dict, print all keys in a dictionary)
dict1 = {'name': 'cat', 'age': 20, 'breed': 'scottish fold'}
print(list(dict1.keys())) #list для того, чтобы просто вывести элементы в список


#Task6 (print both the keys and the values together from a dictionary)
dict1 = {'name': 'cat', 'age': 20, 'breed': 'scottish fold'}
for keys, values in dict1.items(): #возвращает об.представл., который отображает список пар (ключ, значение)
    print(keys, values)

#Task7 (create a dictionary with fruit names as key and quantity as value. Create a fruit list. Use a loop and an "if" statement to print out the number of fruits in the list)
dict2 = {'apple': 45, 'bananas': 20, 'pineapple': 11, 'coconut': 9}
lst1 = ['coconut', 'apple']
for n in lst1:
    if n in dict2:
        print(n, dict2.get(n)) #возвращает значение по ключу

#Task8 (Declare a variable list of names. Using a for loop and .append() method append each item with a Dr. prefix to the new list.)
name = ['Konon', 'Shukin', 'Solonovich']
new_name = []
for n in name:
    new_name.append(f'Dr.{n}')
print(new_name)

#Task9 (Using list comprehension find all of the numbers from 1–1000 that are divisible by 8)
name = [n for n in range(1, 1001) if n % 8 ==0] #тернарное выражение(если я правильно понимаю), тут двоеточие не нужно после if
print(name)


#Task10 (Using while loop, if statement and str() function; iterate through the list and if there is a 100, print it with its index number. i.e.: "There is a 100 at index no: 5")
numbers = [14, 58, 64, 41, '100', 78, 65]
print(numbers)
n = 0
while n < len(numbers):
    if str(numbers[n]) == '100':
        print(f'There is a 100 at index no: {n}')
    n+=1