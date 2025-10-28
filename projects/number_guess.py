import random
num=random.randint(1,100)
guess=int(input("Enter a guess number:"))

if guess<num:
    print("The guess number is too lowwwwwwwww......")
elif guess>num:
    print("The guess number is too highhhhhhhh......")
else:
    print("the guess number {num} is correctttttttt.....")