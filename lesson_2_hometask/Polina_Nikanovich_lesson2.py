#Task1

alien_color = 'green'
if (alien_color == 'green'):
    print('the player just earned 5 points')

alien_color = 'red'
if (alien_color == 'green'):
     print('The player just earned 5 points')

#Task2

alien_color = 'green'
if (alien_color == 'green'):
    print('the player just earned 5 points for shooting the alien')
else:
    print ('the player just earned 10 points')

alien_color = 'yellow'
if (alien_color == 'green'):
    print('the player just earned 5 points for shooting the alien')
else:
    print ('the player just earned 10 points')

#Task3

alien_color = 'green'
if (alien_color == 'green'):
    print('the player just earned 5 points')
elif (alien_color == 'yellow'):
    print('the player just earned 10 points')
else:
    print ('the player just earned 15 points')

alien_color = 'yellow'
if (alien_color == 'green'):
    print('the player just earned 5 points')
elif (alien_color == 'yellow'):
    print('the player just earned 10 points')
else:
    print ('the player just earned 15 points')

alien_color = 'red'
if (alien_color == 'green'):
    print('the player just earned 5 points')
elif (alien_color == 'yellow'):
    print('the player just earned 10 points')
else:
    print ('the player just earned 15 points')

#Task4

age = int(input('Enter age'))
if (age>0 and age<2):
    print('This person is a baby')
elif (age<0):
    print('Incorrect age')
elif (age>=2 and age<4):
    print('This person is a toddler')
elif (age>=4 and age<13):
    print('This person is a kid')
elif (age>=13 and age<20):
    print ('This person is a teenager')
elif (age>=20 and age<65):
    print('This person is an adult')
else:
    print('This person is an elder')

