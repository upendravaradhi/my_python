
 # To count char 
s=input("Enter a String:")
freq={}
for ch in s:
    freq[ch]=freq.get(ch,0)+1
print(freq)

fruits_list=['apple','banana','orange','watermelon']

for index,fruit in enumerate(fruits_list,start=1):
    print(index,fruit)