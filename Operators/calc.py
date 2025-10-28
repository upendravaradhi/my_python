print("welcome to My Calculator")
while True:
    def add(a,b):
        return a+b
    def subtract(a,b):
        return a-b
    def multiply(a,b):
        return a*b
    def divide(a,b):
        if b==0:
            print("Zero division error")
        else:
            return a/b

    a=int(input("Enter a first number:"))
    b=int(input("Enter a second number:"))
    

    print("simple calculator")
    print("Enter 1 for additon")
    print("Enter 2 for substraction ")
    print("Enter 3 for product")
    print("Enter 4 for division")
    print("Type as Exit to stop")
    
    choice=int(input("enter a number for operation:"))
    if choice==5:
        print("Extitng the calculator")
        break
    if choice==1:
        print(f"sum :{add(a,b)}")
    elif choice==2:
        print(f"diff:{subtract(a,b)}")
    elif choice==3:
        print(f"product:{multiply(a,b)}")
    elif choice==4:
        print(f"division:{divide(a,b)}")
    
    else:
        print("invalid operation")
    

