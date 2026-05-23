import random
comp = random.randint(1,100)
while True:
    user = int(input("enter your guess"))
    if comp == user:
        print("you got it right")
        break

    elif comp >user:
        print("try a big number")

    else:
        print("enter a smaller number")
        
        

