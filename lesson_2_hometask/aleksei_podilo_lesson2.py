### Задание #1
alien_color = "green"

if alien_color == "green":
    print("Вы заработали 5 очков")
else:
    pass

if alien_color == "yellow":
    print("Вы заработали 5 очков")
else:
    pass

### Задание #2
alien_color = "green"

if alien_color == "green":
    print("Вы заработали 5 очков")
else:
    print("Вы заработали 10 очков")

alien_color = "yellow"

if alien_color == "green":
    print("Вы заработали 5 очков")
else:
    print("Вы заработали 10 очков")

### Задание #3
alien_color = "green"

if alien_color == "green":
    print("Вы заработали 5 очков")
elif alien_color == "yellow":
    print("Вы заработали 10 очков")
else:
    print("Вы заработали 15 очков")

alien_color = "yellow"

if alien_color == "green":
    print("Вы заработали 5 очков")
elif alien_color == "yellow":
    print("Вы заработали 10 очков")
else:
    print("Вы заработали 15 очков")

alien_color = "red"

if alien_color == "green":
    print("Вы заработали 5 очков")
elif alien_color == "yellow":
    print("Вы заработали 10 очков")
else:
    print("Вы заработали 15 очков")

### Задание #4
age = 25

if age < 2:
    print("Baby")
elif age >= 2 and age < 4:
    print("Toddler")
elif age >= 4 and age < 13:
    print("Kid")
elif age >= 13 and age < 20:
    print("Teenager")
elif age >= 20 and age < 65:
    print("Adult")
else:
    print("Elder")