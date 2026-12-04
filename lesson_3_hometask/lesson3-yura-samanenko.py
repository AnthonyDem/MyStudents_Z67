#Задание1
number = [1,2,3,5,4]
print(sum(number))

#Задание2
sum_even = 0
for sum1 in number:
    if sum1 % 2 == 0:
        sum_even += sum1
print(sum_even)

#Задание3
number_tuple = (2,"age",3,4,"user")
num = 0
while isinstance(number_tuple[num], int):
    print(number_tuple[num])
    num += 1
    if isinstance(number_tuple[num], int) == 0:
        num += 1
        if num >= len(number_tuple):
            break

#Задание4
from enum import Enum
class Temperament(Enum):
    Phlegmatic = 1
    Melancholic = 2
    Sanguine = 3
    Choleric = 4
for man in Temperament:
    print(f"({man})")

#Задание5
Hero = {"aquaman" : "aqua", "flash" : "speed", "halk" : "strong"}
heroes = Hero.keys()
list_heroes = list(Hero.keys())
print(heroes)
print(list_heroes)

#Задание6
print(Hero)

#Задание7
Fruit = {"apple" : 3, "kiwi" : 5, "orange" : 7}
List_fruit = ["Apple","Kiwi","Orange"]
new_fruit = [i.lower() for i in Fruit]
new_list_fruit = [i.lower() for i in List_fruit]
for fruit1 in new_list_fruit:
    if fruit1 in Fruit:
        print(fruit1 + ' - ' + str(Fruit[fruit1]))

#Задание8
doc = ["Bob", "John", "Tom"]
new_doc = []
for name in doc:
    new_doc.append("Dr." + name)
print(new_doc)

#Задание9
score = 0
number_score = range(1, 1001)
for num in number_score:
    if num % 8 == 0:
        score += 1
print(score)

#Задание10
insert_list = ["age", 20, 40, "hello", 100]
count = 0
while count < len(insert_list):
    if insert_list[count] == 100:
        print(f"Значение {str(count)} (100)")
    else:
        print(f"Значение {str(count)} не 100")
    count += 1


