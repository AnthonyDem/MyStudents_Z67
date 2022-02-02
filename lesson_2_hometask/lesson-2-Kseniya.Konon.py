#TASK_1
alien_color = 'green'
if alien_color == 'green':
     print('you have just earned 5 points')


#TASK_2
alien_color = 'red'
if alien_color == 'green':
    print('you have just earned 5 points')
else:
    print('you have just earned 10 points')

alien_color = 'green'
if alien_color == 'green':
    print('you have just earned 5 points')
else:
    print('you have just earned 10 points')

#TASK_3 так быстрее проверять
alien_color = input('Choose a color of the alien you killed (red, green or yellow):')
if alien_color == 'green':
    print('you have just earned 5 points')
elif alien_color == 'yellow':
    print('you have just earned 10 points')
elif alien_color == 'red':
    print('you have just earned 15 points')

##
alien_color = 'red'
if alien_color == 'green':
    print('you have just earned 5 points')
elif alien_color == 'yellow':
    print('you have just earned 10 points')
elif alien_color == 'red':
    print('you have just earned 15 points')

alien_color = 'green'
if alien_color == 'green':
    print('you have just earned 5 points')
elif alien_color == 'yellow':
    print('you have just earned 10 points')
elif alien_color == 'red':
    print('you have just earned 15 points')

alien_color = 'yellow'
if alien_color == 'green':
    print('you have just earned 5 points')
elif alien_color == 'yellow':
    print('you have just earned 10 points')
elif alien_color == 'red':
    print('you have just earned 15 points')

#TASK_4
age = int(input('How old are you?'))
if age < 2:
    print('You are a baby!')
elif age >=2 and age < 4:
    print('Oh, you are a toddler ')
elif age >=4 and age < 13:
    print('you are a kid ')
elif age >=13 and age < 20:
    print('you are a teenager')
elif age >=20 and age < 65:
    print('you are an adult')
elif age >= 65:
    print('you are an elder')
