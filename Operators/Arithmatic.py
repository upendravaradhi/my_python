# # def add(a,b):
# #     while b!=0:
    
# #         carry=a & b
# #         a=a^b
# #         b=carry <<1
# #     return a


# # def sub(a,b):
# #     return add(a,add(~b,1))

# # a=int(input("enter a number:"))
# # b=int(input("enter a number:"))
# # print("subtraction :",sub(a,b))
# # print("Addition :",add(a,b))

# def add(a, b):
#     while b != 0:
#         carry = a & b        # carry
#         a = a ^ b            # sum without carry
#         b = carry << 1       # shift carry
#     return a

# def sub(a, b):
#     return add(a, add(~b, 1))   # a - b using 2’s complement

# # Take input
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# print("Addition :", add(a, b))
# print("Subtraction :", sub(a, b))
