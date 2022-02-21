from openpyxl import Workbook
import json

def convert_from_json_to_xlsx(json_file: str, xlsx_file: str) -> None:
    with open(f'{json_file}. json', 'r') as open_file:
        json_data = json.load(open_file)
excel_file = Workbook()
wb = Workbook()
wba = wb.active

column_headings = list(json_object[0].keys())
wba.append(column_headings)

    for item in json_object:
        wba.append(list(item.values()))

excel_file.save(filename='companies.xlsx')
excel_file.close()
