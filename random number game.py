import random

num1 = random.randint(1, 100)
quess = 0
trys = 0

while quess != num1:
    quess = int(input("guess a number between (1,100): "))
    trys+=1

    if quess == num1:
        print(f"you got it it was {num1}")
        print(f"you got it in {trys}")

    elif quess < num1:
        print("higher")

    elif quess > num1:
        print("lower")
    