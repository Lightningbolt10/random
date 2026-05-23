import random
print("welcome to rps")
computer = random.choice(["rock","scissors","paper"])
user = input("enter your choice ").lower()
print("computer chose : ",computer)
print("you chose",user)

if computer == user:
    print(" it is a tie ")

elif(computer == "rock " and user =="paper") or (computer== "paper " and user =="scissors") or (computer =="scissors" and user=="rock"):
    print("you have won the game")

else:
    print(" you have lost it")
