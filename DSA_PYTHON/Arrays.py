# arr=[1,2,3,4,5]
# print(f"The array is :{arr}")

# # Add element at specific position
# arr.insert(2,22)
# print(f"The array afte adding element at specific index:{arr}")

# #Delete an element in array
# arr.remove(4)
# print(f"Array after remove an element :{arr}")

# # pop means last element delted
# arr.pop()
# print(f"Array after pop is :{arr}")

# Problem_1 : Reverse an Array

# arr=[10,20,30,40,50]
# arr=arr[::-1]
# print(f"The Reversed_Array is :{arr}")

# Two point Technique

# arr=[11,22,33,44]
# start=0
# end=len(arr)-1
# while start<end:
#     arr[start],arr[end]=arr[end],arr[start]
#     start+=1
#     end-=1
# print('Reversed_array:',arr)


# # Problem_2 : Find Max and Min
# arr=[1,2,3,4,9,8,7,4,0]
# max_num=arr[0]
# min_num=arr[0]
# for num in arr:
#     if num>max_num:
#         max_num=num
#     if num<min_num:
#         min_num=num
# print(f"max_element is :{max_num}")
# print(f"min_element is :{min_num}")

# Find second largest

# arr=[1.0,1.1,1.2,1.3,1.4,1.5]
# arr.sort()
# print(f"Second_largest:{arr[-2]}")

# largest=second_largest=float('-inf')

# for num in arr:
#     if num>largest:
#         second_largest=largest
#         largest=num
#     elif num>second_largest and num!=largest:
#         second_largest=num
# print("second_largest:",second_largest)


# array=[1,1,1,2,2,3,4,5,5,6]
# result=[]
# for num in array:
#     if num not in result:
#         result.append(num)
# print(result)

# # find missing numbers  but it is not efficeint
# arr=[1,2,4]
# n=max(arr)
# print(sum(arr))
# Expected_sum=n*(n+1)//2
# miss_number=Expected_sum-sum(arr)
# print(miss_number)

# arr=[11,1,20]
# miss_num=[]
# arr.sort()
# for i in range(arr[0],arr[-1]):
#     if i not in arr:
#         miss_num.append(i)
# print(miss_num)

# result=arr+miss_num
# result.sort()
# print(result)

# def find_index(arr,target):
#     for i in range(0,len(arr)-1):
#         if arr[i]+arr[i+1]==target:
#             return (i,i+1)
#         else:
#             return 'Target not found'
# arr=list(map(int,input("Enter the array:").split()))
# target=int(input("enter the target value:"))
# result=find_index(arr,target)
# print(result)

import array as arr 
# numbers=arr.array('i',[10,20,30,40,50])
# print(numbers)

# list=[11,22,33,44,55]
# arr_1=arr.array('i',list)
# for num in arr_1:
#     print(num)


# arr_2=arr.array('i',list)
# arr_2.insert(2,3)
# print(arr_2)

# arr_2.remove(19)
# print(arr_2)

# Reverse an array
# list=[10,20,30,40,50]
# left,right=0,len(list)-1
# while left<=right:
#     list[left],list[right]=list[right],list[left]
#     left+=1
#     right-=1
# print(f"The Reversed_array:{list}")


# import array as arr
# num=arr.array('i',[1,2,3,4,1.2])   # output is error because the 1.2 is not a integer
# print(num)