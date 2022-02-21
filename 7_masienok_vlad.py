import openpyxl
import json

with open ("7_v_m.json") as file:
    data=json.load(file)
"""for movie in data['vm']:
    name=vm['id']
    name1=vm['bot']
    name2=vm['text']
    name3=vm['name']
    name4=vm['interactions']
    name5=vm['runs_per_pipeline_user']
    name6=vm['ctr']
    name7=vm['share_type']
    name8=vm['full_url']
    name9=vm['qr_code']
    name10=vm['to_flow']
    name11=vm['flow_name']
    print(name1,name2,name3,name4,name5,name6,name7,name8,name9,name10,name11)"""
book=openpyxl.Workbook()
sheet=book.active
sheet['A1']='ID'
sheet['B1']='BOT'
sheet['C1']='TEXT'
sheet['D1']='NAME'
sheet['E1']='INTERACTIONS'
sheet['F1']='RUNS_PER_PIPELINE_USER'
sheet['G1']='CTR'
sheet['H1']='SHARE_TYPE'
sheet['I1']='FULL_URL'
sheet['J1']= 'QR_CODE'
sheet['K1']= 'TO_FLOW'
sheet['L1']='FLOW_NAME'

row = 2
for movie in data['vm']:
    sheet[row][0].value=data['id']
    sheet[row][1].value=data['bot']
    sheet[row][2].value=data['text']
    sheet[row][3].value=data['name']
    sheet[row][4].value=data['interactions']
    sheet[row][5].value=data['runs_per_pipeline_user']
    sheet[row][6].value=data['ctr']
    sheet[row][7].value=data['share_type']
    sheet[row][8].value=data['full_url']
    sheet[row][9].value=data['qr_code']
    sheet[row][10].value=data['to_flow']
    sheet[row][11].value=data['flow_name']
    row +=1

book.save("book1.xlsx")
book.close()



#Hometask №4 lesoon 5
MEMO =dict()


def memo_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        key = str(func.__name__) + str(args)
        if key in MEMO:
            print(f'func {func.__name__}{args} in cache')
            return MEMO[key]
        else:
            value = func(*args, **kwargs)
            MEMO[key] = value
            return MEMO[key]

    return wrapper


@memo_decorator
def multiply(first_number: Union[int, float], second_number: Union[int, float]) -> Union[int, float]:
    return first_number * second_number


@memo_decorator
def divide(first_number: Union[int, float], second_number: Union[int, float]) -> Union[int, float]:
    return first_number / second_number


print(multiply(22,1))
print(multiply(15,10))
print(multiply(10,7))
print(divide(10,4))
print(divide(2, 1))
print(divide(112, 611))




