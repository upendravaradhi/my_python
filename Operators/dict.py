# # my_dict={
# #     "Name":"upendra",
# #     "Age":23,
# #     "place":"Anantapur"
# # }

# # print(my_dict["Name"])
# # print(my_dict.get("Age"))
# # print(my_dict.get("MobileNo"))
# # print(my_dict["Mobile"])

# dict={
#     "Name":"Upendra",
#     "Age":23,
#     "Place":"Ananatapur",
#     "Mobile":9392385372
# }

# print(dict["Mobile"])   #9392385372
# print(dict.get("Email"))  # None because the key doesnot exist

# for key,value in dict.items():
#     print(key,":",value)

# dict["Age"]=22
# print(dict)

# Movie={
#     "Name":"Kantara",
#     "Language":"Telugu",
#     "Price":150,
#     "Hero":"Rishab"
# }
# keys,values=zip(*Movie.items())
# print(list(keys))
# print(list(values))
# key=("name","age")
# value=("my",20)
# record=zip(key,value)
# print(dict(record))
# print(list(record))

# word="upendra"
# freq={}
# for char in word:
#     freq[char]=freq.get(char,0)+1
# print(freq)

# s="aabbccddeeefgfgfhijkik"
# freq={}
# for char in s:
#     freq[char]=freq.get(char,0)+1
# print(freq)

# for c in s:
#     if s.count(c)==1:
#         print(c)
#         break
# for ch in s:
#     print(ch,s.count(ch))

# s1='silent'
# s2='listen'
# if(sorted(s1)==sorted(s2)):
#     print("Anagram")
# for char in s1:
#     print(char,s1.count(char))

# for c in s2:
#     print(c,s2.count(c))

s='programming'
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        print(s[i:j],end=" ,")