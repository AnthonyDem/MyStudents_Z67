from typing import NoReturn


def check_color_1(alien_color: str) -> NoReturn:
    """
    Check alien color to determine how many points you earned
    :param alien_color: any color you want
    """
    if alien_color == 'green':
        print("You just earned 5 points")


def check_color_2(alien_color: str) -> NoReturn:
    """
    Check alien color to determine how many points you earned
    :param alien_color: any color you want
    """
    if alien_color == 'green':
        print("You just earned 5 points")
    else:
        print("You just earned 10 points")


def check_color_3(alien_color: str) -> NoReturn:
    """
    Check alien color to determine how many points you earned
    :param alien_color: any color you want
    """
    if alien_color == 'green':
        print("You just earned 5 points")
    elif alien_color == 'yellow':
        print("You just earned 10 points")
    else:
        print("You just earned 15 points")


def check_age_4(person_age: int) -> NoReturn:
    """
    Check person age to determine stage of life
    :param person_age: any age you want
    """
    if person_age < 2:
        print("You are a baby")
    elif (person_age >= 2) and (person_age < 4):
        print("You are a toddler")
    elif (person_age >= 4) and (person_age < 13):
        print("You are a kid")
    elif (person_age >= 13) and (person_age < 20):
        print("You are a teenager")
    elif (person_age >= 20) and (person_age < 65):
        print("You are an adult")
    else:
        print("You are an elder")


colors = ['green', 'yellow', 'red']

print("Check first task")

for color in colors:
    check_color_1(color)

print("Check second task")

for color in colors:
    check_color_2(color)

print("Check third task")

for color in colors:
    check_color_3(color)

ages = [30, 1, 47, 15, 93, 10]

print("Check fourth task")

for age in ages:
    check_age_4(age)
