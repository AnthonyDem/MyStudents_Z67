#Alien_vs_Students
Some_alien=str(input('What kind a color was be alien?'))
if (Some_alien=='green'):
    print('5 points')
if (Some_alien=='yellow'):
    print('10 points')
if (Some_alien=='red'):
    print('15 points')
elif (Some_alien !='green') and (Some_alien !='yellow') and (Some_alien !='red'):
    print('You get 20 points')

#STAGE_of_LIFE
age=int(input('How old are you'))
if (age<=2):
    print('This person is a baby')
elif (age==2) or (age<4):
    print('This person is a toddler')
elif (age>=5) and (age<13):
    print('This person is a kid')
elif (age >= 13) and (age < 20):
    print('This person is a teenager')
elif (age >= 20) and (age < 65):
    print('This person is an adult')
else:
    print('The person is an elder')
