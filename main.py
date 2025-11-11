import random   
secret=random.randint(1,100)
print("I am thinking of a number between 1 and 100,guess the number!")
while True:
    guess=int(input("Enter your guess"))
    if secret==guess:
        print("congratulations!You got the right number!The number is ",secret)
        break
    elif guess>secret:
        print("Too high!guess a smaller number") 
    elif guess<secret:
        print("Too small!guess a higher number")
    else:
        print("invalid input")