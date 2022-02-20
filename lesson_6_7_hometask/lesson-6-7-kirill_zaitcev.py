
import openpyxl
import json

with open('data.json') as file_json:
    data = json.load(file_json)
print(data)

book = openpyxl.Workbook()

sheet = book.active

row = 0
for str in data:
    row += 1
    column = 0
    for key in str:
        column += 1
        if row == 1:
            sheet.cell(row, column).value = key
            row += 1
        sheet.cell(row, column).value = str[key]

book.save("data.xlsx")
book.close()

