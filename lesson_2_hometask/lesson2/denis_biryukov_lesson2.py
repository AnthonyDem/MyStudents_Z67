# Task 1

# Task 1.1
alien_color = 'green'
if alien_color == 'green':
    print('You just earned 5 points')

# Task 1.2
alien_color = 'red'
if alien_color == 'green':
    print('You just earned 5 points')

# Task 2

# Task 2.1
alien_color = 'green'
if alien_color == 'green':
    print('you just earned 5 points for shooting the alien')
else:
    print('you just earned 10 points for shooting the alien')

# Task 2.2
alien_color = 'yellow'
if alien_color == 'green':
    print('you just earned 5 points for shooting the alien')
else:
    print('you just earned 10 points for shooting the alien')

# Task 3

# Task 3.1
alien_color = 'green'
if alien_color == 'green':
    print('you earned 5 points')
elif alien_color == 'yellow':
    print('you earned 10 points')
else:
    print('you earned 15 points')

# Task 3.2
alien_color = 'yellow'
if alien_color == 'green':
    print('you earned 5 points')
elif alien_color == 'yellow':
    print('you earned 10 points')
else:
    print('you earned 15 points')

# Task 3.3
alien_color = 'red'
if alien_color == 'green':
    print('you earned 5 points')
elif alien_color == 'yellow':
    print('you earned 10 points')
else:
    print('you earned 15 points')

# Task 4

age = int(input('choose your age: '))
if age < 2:
    print('you are a baby')
elif age >= 2 and age < 4:
    print('you are a toddler')
elif age >= 4 and age < 13:
    print('you are a kid')
elif age >= 13 and age < 20:
    print('you are a teenager')
elif age >= 20 and age < 65:
    print('you are an adult')
else:
    print('you are an elder')
