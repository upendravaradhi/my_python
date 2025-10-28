n=int(input("Enter a number:"))
try:
    print(n%0)
except ZeroDivisionError:
    print("we can't divide by zero")
else:
    print("No errors Occured ...........!")
finally:
    print("The Program is completed")


x=5
try:
    print(10%5)
except ValueError:
    print('The value error is found')
else:
    print('the Error not found')
finally:
    print("The program Execution ")

