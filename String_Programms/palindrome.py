# # Program_1

# s=input("Enter a String:").split()
# if s==s[::-1]:
#     print("Palindrome ")
# else:
#     print("Not a palindrome")

# # Method_2

# s=input("Enter a string:")
# rev=''
# for char in s:
#     rev=char+rev

# if s==rev:
#     print("It is a Palindrome")
# else:
#     print('Not a palindrome')

# Anagrams
s1=input("Enter s1:")
s2=input("Enter s2:")
if set(s1)==set(s2):
    print("It is a Anagram")
else:
    print("not a Anagram")