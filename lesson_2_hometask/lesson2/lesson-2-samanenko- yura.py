# Задание 1
alien_color_green = "green"
alien_color_red = "red"
alien_color_yellow = "yellow"
point = "green"
if alien_color_green == "yellow":
    print("Вы заработали 5 очков")
if alien_color_red == point:
    print("Вы заработали 10 очков")
else:
    print("Вы ничего не заработали")

# Задание 2
alien = "rad"
if alien_color_green == alien:
    print("Вы заработали 5 очков")
if alien_color_green != alien:
    print("Вы заработали 10 очков")
else:
    print("Вы ничего не заработали")

# Задание 3
alien_colorg = "green"
alieng = "green"
if alien_colorg == alieng:
    print("Вы заработали 5 очков")
elif alien_colorg != alieng:
    print("Вы заработали 0 очков")


alien_colorr = "red"
alienr = "red"
if alien_colorr == alienr:
    print("Вы заработали 10 очков")
elif alien_colorr != alienr:
    print("Вы заработали 0 очков")

alien_colory = "yellow"
alieny = "yellow"
if alien_colory == alieny:
    print("Вы заработали 15 очков")
elif alien_colory != alieny:
    print("Вы заработали 0 очков")

# Задание 4
person_age = 15
if person_age < 2:
    print("Baby")
elif person_age == 2 and person_age < 4:
    print("Toddler")
elif person_age > 4 and person_age < 13:
    print("Kid")
elif person_age > 13 and person_age < 20:
    print("Teenager")
elif person_age > 20 and person_age < 65:
    print("Adult")
else:
    print("Elder")
