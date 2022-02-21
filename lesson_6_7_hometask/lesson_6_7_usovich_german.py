import json
from openpyxl import Workbook


def convert_json(path_json: str, path_xlsx: str) -> None:
    """
    Convert .json file to .xlsx file
    :param path_json: path to json file
    :param path_xlsx: path to xlsx file
    """
    with open(path_json) as json_file:
        json_data = json.load(json_file)

    wb = Workbook(write_only=True)
    sheet = wb.create_sheet()

    headers = list(json_data[0])
    sheet.append(headers)

    for json_list in json_data:
        sheet.append(list(json_list.values()))

    wb.save(path_xlsx)


path_json = "./data.json"
path_xlsx = "./companies.xlsx"

convert_json(path_json, path_xlsx)
