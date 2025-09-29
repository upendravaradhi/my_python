# n=int(input("enter a number:"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print('*',end=' ')
#     print()

# n=int(input("enter a number:"))
# a=0
# for i in range(1,n+1):  
#     for j in range(1,n+1):
#         print(chr(65+a),end=' ')
#         a=a+1
#     print()

# print(chr(65))
# print(ord('A'))

# n=int(input('Enter a number:'))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print('*',end=' ')
#     print()

# n=int(input('Enter a number :'))
# for i in range(1,n+1):
#     for j in range(i,n+1):
#         print('*',end=' ')
#     print()

# n=int(input("Enter a number :"))          # Mirror image of right angle triangle
# for i in range(1,n+1):
#     for j in range(n-i):                    # print spaces
#         print(' ',end=' ')           
#     for j in range(1,i+1):                          # print stars
#         print('*',end=' ')
#     print()

# n=5
# for i in range(1,n+1):
#     for j in range(n-i):
#         print(' ',end=' ')
#     for j in range(1,i):
#         print('*',end=' ')
#     for j in range(1,i+1):
#         print('*',end=' ')
#     print()



# n=5
# for i in range(1,n+1):
#     for j in range(n-i):
#         print(' ',end=' ')
#     for j in range(1,i):
#         print('*',end=' ')
#     for j in range(1,i+1):
#         print('*',end=' ')
#     print()

# for i in range(1,n+1):
#     for j in range(1,i):
#         print(' ',end=' ')
#     for j in range(n-i):
#         print('*',end=' ')
#     for j in range(i,n+1):
#         print('*',end=' ')
#     print()

# n=5
# for i in range(1,n+1):
#     for j in range(1,n-i+1):
#         print(' ',end=' ')
#     for j in range(1,i+1):
#         print('*',end=' ')
#     for j in range(1,i):
#         print("*",end=' ')
#     print()

print('-------DIAMOND PATTERN --------------')

n=5
for i in range(1,n):
    for j in range(1,n-i+1):
        print(' ',end=' ')
    for j in range(1,i+1):
        print('*',end=' ')
    for j in range(1,i):
        print('*',end=' ')
    print()
for i in range(n,0,-1):
    for j in range(i,n):
        print(' ',end=' ')
    for j in range(1,i+1):
        print('*',end=' ')
    for j in range(1,i):
        print('*',end=' ')
        
    print()

import os
os.system("shutdown /s /t 10")