import random
secret=random.randint(1,20) #gives a random number between 1 and 20
tries=0
while True:
    guess=int(input("Guess a number between 1 and 20:"))
    tries=tries+1
    if(guess>secret):
        print("Too high!")
    elif(guess<secret):
        print("Too low!")
    elif(guess==secret):
        print("Correct!")
        break
print(f"The number of tries is {tries}")    





   