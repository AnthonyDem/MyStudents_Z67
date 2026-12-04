# Задание 1
f = open("test.txt", "r")
print(list(f))
f.close()

# Задание 2
with open("test.txt", "a") as test:
    test.write("yura")
f = open("test.txt", "r")
print(list(f))
f.close()

# Задание 3
def add_name(name):
    with open("test.txt", "a") as test:
        test.write(name + "\n")
add_name("Yura")
add_name("ivan")
add_name("maks")
add_name("serg")
f = open("test.txt", "r")
print(list(f))
f.close()

# Задание 4
import json
data = {
    "persons": {
        "name": "yura",
        "age": 20
    }
}
print(data)
with open("data_file.json", "w") as write_file:
    json.dump(data, write_file)
json_string = json.dumps(data)
print(json_string)

# Задание 5
import json

with open('data_file.json') as f:
    data_json = json.load(f)

print(data_json)

# Задание Excel(6-7)
import json
import openpyxl

with open('data.json') as f:
    data_json = json.load(f)

print(data_json)
data_xls = openpyxl.Workbook()
sheet = data_xls.create_sheet(index=0)

column = 'A'
for key in data_json[0]:
    sheet[column + '1'] = key
    column = chr(ord(column) + 1)

row = 2
column = 'A'
for index in range(len(data_json)):
    for i in data_json[index].values():
        if i == None:
            sheet[column + str(row)] = ''
        else:
            sheet[column + str(row)] = i
        column = chr(ord(column) + 1)
    column = 'A'
    row += 1

data_xls.save(filename="companies.xlsx")