
people = ["ianek"]
trys = 0
while True:

    spasword = input("Enter your password: ")
    pasword = spasword.lower()

    if pasword in people:
        print("------------------")
        print("Welcome back")
        print("change password ?")
        newpass = input("-->")
        people[0] = newpass

    else:
        trys+=1
        if trys<3:
            print("Try again")
        elif trys==3:
            print("to many wrong atempts")

            break



