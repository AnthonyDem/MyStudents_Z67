from openpyxl import Workbook
import json


def convert_from_json_to_xlsx(json_file: str, xlsx_file: str) -> None:
    with open(f"{json_file}.json", "r") as open_file:
        json_object = json.load(open_file)

    wb = Workbook()
    ws = wb.active

    column_headings = list(json_object[0].keys())
    ws.append(column_headings)

    for item in json_object:
        ws.append(list(item.values()))

    wb.save(f"{xlsx_file}.xlsx")


convert_from_json_to_xlsx("data", "companies")
