### Задание #1
alien_color = "green"

if alien_color == "green":
    print("The player has just earned 5 points")

if alien_color == "yellow":
    print("The player has just earned 5 points")

### Задание #2
alien_color = "green"

if alien_color == "green":
    print("The player has just earned 5 points")
else:
    print("The player has just earned 10 points")

alien_color = "yellow"

if alien_color == "green":
    print("The player has just earned 5 points")
else:
    print("The player has just earned 10 points")

### Задание #3
alien_color = "green"

if alien_color == "green":
    print("The player has just earned 5 points")
elif alien_color == "yellow":
    print("The player has just earned 10 points")
else:
    print("The player has just earned 15 points")

alien_color = "yellow"

if alien_color == "green":
    print("The player has just earned 5 points")
elif alien_color == "yellow":
    print("The player has just earned 10 points")
else:
    print("The player has just earned 15 points")

alien_color = "red"

if alien_color == "green":
    print("The player has just earned 5 points")
elif alien_color == "yellow":
    print("The player has just earned 10 points")
else:
    print("The player has just earned 15 points")

### Задание #4
age = 25

if age < 2:
    print("The person is an Baby")
elif age >= 2 and age < 4:
    print("The person is an Toddler")
elif age >= 4 and age < 13:
    print("The person is an Kid")
elif age >= 13 and age < 20:
    print("The person is an Teenager")
elif age >= 20 and age < 65:
    print("The person is an Adult")
else:
    print("The person is an Elder")