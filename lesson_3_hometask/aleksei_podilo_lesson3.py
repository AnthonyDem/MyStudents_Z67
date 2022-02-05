### Task #1
my_list = ["Aleksei", 32, "Tanja", 26, "Alexander", 35, "Andrey", 17, "Anton", 33]
result = 0

for i in my_list:
    if isinstance(i, int):
        result += i
print(result)

### Task #2
my_list = ["Aleksei", 32, "Tanja", 26, "Alexander", 35, "Andrey", 17, "Anton", 33]
result = 0

for i in my_list:
    if isinstance(i, int) and i % 2 == 0:
        result += i
print(result)

### Task #3
my_tuple = ("Aleksei", 32, "Tanja", 26, "Alexander", 35, "Andrey", 17, "Anton", 33)

for i in my_tuple:
    if isinstance(i, int):
        print(i)

### Task #4
my_list = ["Aleksei", "Tanja", "Alexander", "Andrey", "Anton"]

for i in enumerate(my_list):
    print(i)

### Task #5
my_dict = {"Aleksei": 32, "Tanja": 26, "Alexander": 35, "Andrey": 17, "Anton": 33}

for i in my_dict:
    print(i)

### Task #6
my_dict = {"Aleksei": 32, "Tanja": 26, "Alexander": 35, "Andrey": 17, "Anton": 33}

for i in my_dict:
    print(i, my_dict[i])

### Task #7
my_dict = {"Apple": 1, "Orange": 2, "Bananas": 3}
my_list = ["Apple", "Bananas"]

for fruit in my_list:
    if fruit in my_dict:
        print(my_dict[fruit])

### Task #8
my_list = ["Aleksei", "Tanja", "Alexander", "Andrey", "Anton"]
my_list_new = []

for name in my_list:
    my_list_new.append(f"Dr. {name}")
print(my_list_new)

### Task #9
for i in range(0, 1001, 8):
    print(i)

### Task #10
my_list = [1, 10, 100, 1000, 10000]
i = 0

while i < len(my_list):
    if my_list[i] == 100:
        print("There is a 100 at index no:" + str(my_list.index(my_list[i])))
    i += 1