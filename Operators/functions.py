def fun():
    print("hello,World!")
fun()

def fun(name):
    print("hello,world!",name)
fun('upendra')

def fun(name="unknown"):
    print(f"Myself {name}")
fun("upendra")
fun()

def fun(name,age):
    print(name,age)
fun(age=23,name='upender')


def fun(*marks):
    print(f"My_marks:{marks}")
fun(10,20,30,40)

def fun(a,b,*marks):
    print(f"My_marks:{marks}")
fun(10,20,30,40)

def fun(**details):
    print(f"My_Details:{details}")
fun(name="upendra",age=23)

print("----------------->function_programs<--------------------")

# print("to find even/odd")
# def even_odd(num):
#     if num%2==0:
#         # print(f"Given number {num} is even")
#         even_list.append(num)
#     else:
#         # print(f"Given number {num} is odd")
#         odd_list.append(num)
# n=int(input("Enter a number :"))
# even_list=[]
# odd_list=[]
# for i in range(1,n+1):
#     even_odd(i)
    
# print(even_list)
# print(odd_list)

print("<------------------------prime Number------------------------->")

# def prime(num):
#     if num>1:
#         count=0
#         for i in range(1,num+1):
#             if num%i==0:
#                 count+=1
#         if count==2:
#             print("prime")
#         else:
#             print("Not a prime")
#     else:
#         print("Not a prime")

# n=int(input("enter a number:"))
# prime(n)

# def my_prime(num):
#     if num<=1:
#         print("Not a prime ")
    
#     else :
#         count=0
#         for i in range(1,num+1):
#             if num%i==0:
#                 count+=1
#         if count==2:
#             print("prime")
#         else:
#             print("Not a prime")


# n=int(input("enter a number:"))
# my_prime(n)

# def prime(num):
#     count=0
    
#     for i in range(1,num+1):
#         if num%i==0:
#             count+=1
#     if count==2:
#         prime_list.append(num)
# n=int(input("enter a number:"))
# prime_list=[]
# for i in range(1,n+1):
#     prime(i)
# print(prime_list)


# a=0
# b=1
# n=int(input("Enter a number:"))
# for i in range(1,n+1):
#     print(a,end=" ")
#     a,b=b,a+b
# print( )
# def fib(num):
#     a,b=0,1
#     result=[]
#     for i in range(1,n+1):
#         result.append(a)
#         a,b=b,a+b
#     return result
# n=int(input("enter a number"))
# print(fib(n))

# def sum(n):
#     if n==0:
#         return 0
#     else:
#         return n + sum(n-1)
# num=int(input("Enter a number:"))
# print(sum(num))

# def fib(num):
#     result=[]
#     a,b=0,1
#     for i in range(1,num+1):
#         result.append(a)
#         a,b=b,a+b
#     return result
# n=int(input("enter a number :"))
# print(fib(n))

# def fib_sum(num):
#     sum=0
#     a,b=0,1
#     for i in range(1,num+1):
#         sum=sum+a
#         a,b=b,a+b
#     return sum
# n=int(input("enter a number:"))
# print("the fib_sum is :",fib_sum(n))

# def fun(num):
#     if num==5:
#         return
#     print(num)
#     fun(num+1)
# fun(1)

# def natural_num(num):
#     if num==10:
#         return 
#     print(num,end=' ')
#     natural_num(num+1)

# natural_num(1)

def fib(num):
    if num<=1:
        return num
    else:
        return fib(num-1)+fib(num-2)
n=int(input("Enter a number:"))
for i in range(0,n):
    print(fib(i))
