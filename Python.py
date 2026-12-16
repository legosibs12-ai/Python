def reward():
    print("Now for guessing you get ")
    if age <= 10:
        print("You get a lollipop")
    elif age >= 12:
        print("You get a jolly rancher")
    else:
        print("You get a snickers")



age = int(input(print("How old are you? ")))

if age <= 10:
    print("You such a baby")
elif age >= 12:
    print("Wow, you finished elementary school")
else:
    print("So close")
    
num = 3

favorite_num = int(input(print("Guess my favorite number")))


while not favorite_num == num:
    favorite_num = int(input(print("Guess my favorite number")))
    if favorite_num == num:
        break
    
print("Good job")
reward()