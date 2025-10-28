# # # a='upendra'
# # # print(a)

# # # print(a.upper())
# # # print(a.swapcase())
# # # print(a.title())

# # x= """"would you like me to give real-time examples with output (like a small practice sheet)?
# # That will help you understand how to use each method in actual Python code.
# # """
# # print(x.lower())


# # print(x.title())
# # print('------------')
# # print(x.capitalize())

# # c="upendra9392"

# # print(c.isalnum())
# # print(c.isalpha())
# # print(c.startswith('upen'))
# # print(c.replace("upendra",'varadhi'))

# # s=input()
# # v=c=0
# # vowels='aeiouAEIOU'
# # for char in s:
# #     if char in vowels:
# #         v+=1
# #     else:
# #         c+=1
# # print(f"The no of vowels in a given {s} is : {v}")
# # print(f"The no of consonants in a given {s} is : {c}")

# # s=input()
# # v=c=0
# # vowels='aeiouAEIOU'
# # for char in s:
# #     if char in  isalpha:
# #         v+=1
# #     else:
# #         c+=1
# # print(f"The no of vowels in a given {s} is : {v}")
# # print(f"The no of consonants in a given {s} is : {c}")

# # s=input()
# # freq={}
# # for char in s:
# #     freq[char]=freq.get(char,0)+1
# # max_char=max(freq,key=freq.get)
# # print(freq)
# # print(max_char)

# s1=input("Enter a string:")
# result=''
# for char in s1:
#     if char not in result:
#         result+=char
# print(result)

# s2=input("Enter a string:")
# freq={}
# for char in s2:
#     freq[char]=freq.get(char,0)+1
# max_freq=max(freq,key=freq.get)
# print(max_freq)

# print("To find the Longest Word ")

# s3=input("Enter a string:")
# words=s3.split()
# c=len(words)
# max_word=max(words,key=len)
# print(max_word)
# print(f"count of words :{c}")

# s="upendraaa"
# print(sorted(set(s)))

s="Hello,Python_Programming"
v="aeiouAEIOU"
v_count=0
c_count=0
for char in s:
    if char in v:
        v_count+=1
    else:
        c_count+=1
print(f"The length of word:{(s)}")
print(f"The count of Vowels is:{v_count}")
print(f"The count of Consonants is:{c_count}")
