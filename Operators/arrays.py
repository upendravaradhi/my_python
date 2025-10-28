arr=[10,20,30,40]

# Access the element
print(arr[0])

# Modify the array
arr[0]=0
print("modified_array",arr)
print("length of array",len(arr))

# Append 
print(arr,arr.append(50))   # Here the 50 is added and h=then it returns none
arr.append(50)
print(arr)
# Extend
arr_1=[10,20]
arr_1.extend([30,40,50])
print(arr_1)

# Insert add element at specific index
arr_2=[10,20,30]
arr_2.insert(3,33)
print(arr_2)

# Remove the element

arr_3=[10,20,30,40,40,40,50,50]
arr_3.remove(40)
print(arr_3)

# Pop
arr_3.pop()
print(arr_3)
print(len(arr_3))
arr_3.pop(5)
print(arr_3)

# to find the index value of a number
print(arr_3.index(40))

# Count of a number
print(arr_3.count(40))

# Reverse the number

arr_3.reverse()
print(arr_3)

# Slicing
reversed_arr=arr_3[::-1]
print(arr_3)

