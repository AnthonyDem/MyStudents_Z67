# task1

# with open('test.txt', mode='r') as spell_file:
#     print(spell_file.read())
#     spell_file.close()

# task2
from typing import Any

with open('test.txt', mode='a') as spell_file:
    spell_file.write('\nBananas')
print(spell_file)
spell_file.close()

# task3
with open('test.txt', 'r') as f:
    spell_file = f.readlines()
print(spell_file)
spell_file.close()

# task4
import json

dict_1 = dict(name='Kris', age=25, city='Minsk')
filename = 'dict_1.json'
with open(filename, 'w') as f:
    json.dumps(dict_1, f)

# task5
dict_1= dict(name='Kris', age=25, city='Minsk')
filename = 'dict_1.json'
with open(filename, 'w') as f:
    return json.dump(dict_1, f)



