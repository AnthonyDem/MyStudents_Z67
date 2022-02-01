"""Task description is in the file README.md"""

# Task 1:
alien_color = "green"
if alien_color == "green":
    print("the player has just earned 5 points")

alien_color = "red"
if alien_color == "green":
    print("the player has just earned 5 points")

# Task 2:
alien_color = "red"
if alien_color == "green":
    print("the player has just earned 5 points for shooting the alien")
else:
    print("the player has just earned 10 points")

# Task 3:
alien_color = "green"
if alien_color == "green":
    print("the player earned 5 points")
elif alien_color == "yellow":
    print("the player earned 10 points")
else:
    print("the player earned 15 points")

alien_color = "yellow"
if alien_color == "green":
    print("the player earned 5 points")
elif alien_color == "yellow":
    print("the player earned 10 points")
else:
    print("the player earned 15 points")

alien_color = "red"
if alien_color == "green":
    print("the player earned 5 points")
elif alien_color == "yellow":
    print("the player earned 10 points")
else:
    print("the player earned 15 points")

# Task4:
age = int(input("enter the person's age\n"))
if age < 2:
    print("the person is a baby")
elif age >= 2 and age < 4:
    print("the person is a toddler")
elif age >= 4 and age < 13:
    print("the person is a kid")
elif age >= 13 and age < 20:
    print("the person is a teenager")
elif age >= 20 and age < 65:
    print("the person is an adult")
else:
    print("the person is an elder")
