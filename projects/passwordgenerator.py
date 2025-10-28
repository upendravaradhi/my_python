print("<-------Welcome to password Generator--------->")
import random

letters=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z'
         'A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
digits=['0','1','2','3','4','5','6','7','8','9']
symbols=['!','@','#','$','%','^','&','*','_']

password_list=[]
n_letters=int(input("Enter a number of letters:"))
n_digits=int(input("Enter no of digits:"))
n_symbols=int(input("Enter no of symbols:"))

for i in range(n_letters):
    char=random.choice(letters)
    password_list.append(char)
for i in range(n_digits):
    char=random.choice(digits)
    password_list.append(char)
for i in range(n_symbols):
    char=random.choice(symbols)
    password_list.append(char)
print(password_list)

random.shuffle(password_list)
print(f"the suffled list is:{password_list}")
password=''
for char in password_list:
    password+=char
print(f"The Generated password is:{password}")