# #Program_1
# n=int(input("Enter a number:"))
# count_odd=0
# while n>0:
#     rem=n%10
#     if rem%2==1:
#         count_odd+=1
#     n//=10

# print(f"The count of odd digits in {n} is : {count_odd}")  

# #program_2

# n=int(input("enter a number :"))
# no_of_digits=int(input("Enter the no.of digits:"))
# product=1

# i=1
# while i<=no_of_digits:
#     rem=n%10
#     product*=rem
#     n//=10
#     i+=1
# print(product)

# #program_3

# n=int(input("Enter a number:"))
# no_of_digits=int(input("Enter no.of.digits:"))
# sum=0
# i=1
# while i<=no_of_digits:
#     rem=n%10
#     sum+=rem
#     n//=10
#     i+=1
# print(sum)

# Prgrom__4

# n=int(input("Enter a number:"))
# sum=0
# while n>0:
#     rem=n%10
#     sum=sum+rem
#     n=n//100
# print(f"sum is :{sum}")

n=int(input("Enter a number:"))
sum=0
while n>0:
    n//=10
    rem=n%10
    sum=sum+rem
    n//=10
print(sum)