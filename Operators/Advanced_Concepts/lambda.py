add=lambda a,b:a+b
print(add(10,20))

mul=lambda a,b:a*b
print(f"The Product is:{mul(10,10)}")

print((lambda a,b:a**b)(2,3))

def double(num):
    return num*2
nums=[1,2,3,4,5]
result=map(double,nums)
print(list(result)) 

