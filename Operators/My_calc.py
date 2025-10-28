def add(num1,num2):
    return num1+num2

def sub(num1,num2):
    return num1-num2

def mul(num1,num2):
    return num1*num2

def divide(num1,num2):
    try:
        return num1/num2
    except ZeroDivisionError:
        print("can't divide by zero")
        exit()
    
print("Available operations +,-,*,/,exit")
try:
    num1=float(input("Enter a number_1:"))
except ValueError:
    print("It is not a valid input try again")
    exit()
while True:
    operator=input("enter a operator :").lower()
    if operator=="exit":
        print("good byeeeeee...........!")
        break
    try:
        num2=float(input("Enter a number_2:"))
    except ValueError:
        print("It is not a valid input")
        exit()
    if operator=="+":
        result=add(num1,num2)
    elif operator=="-":
        result=sub(num1,num2)
    elif operator=="*":
        result=mul(num1,num2)
    elif operator=="/":
        result=divide(num1,num2)
    
    else:
        print("invalid operation")
        continue

    print(f"Result:{result}")
    num1=result