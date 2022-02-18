import json
import openpyxl

with open('data.json') as file:
    data_json = json.load(file)

excel_homework = openpyxl.Workbook()
excel_sheet = excel_homework.create_sheet(title='Lesson 7 homework', index=0)

column = 'B'
for key in data_json[0]:
    excel_sheet[column + '1'] = key
    column = chr(ord(column) + 1)

row = 2
column = 'B'
for index in range(len(data_json)):
    excel_sheet['A' + str(index + 2)] = 'company ' + str(index + 1)
    for value in data_json[index].values():
        if value == None:
            excel_sheet[column + str(row)] = 'None'
        else:
            excel_sheet[column + str(row)] = value
        column = chr(ord(column) + 1)
    column = 'B'
    row += 1

excel_homework.save(filename="companies.xlsx")
excel_homework.close()