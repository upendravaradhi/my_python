# f=open("file.txt","w")
# f.write("hi, Hello, this is upendra.....!")
# f.close()
# f=open("file.txt","r")
# print(f.read())
# f.close()

# with open("my.txt",'w') as f:
#     f.write("heloooooooooooooooooooooooooo")

# with open("my.txt","r") as e:
#     print(e.read())

# with open("C:/Users/upend/OneDrive/Documents/test.txt","w") as f:
#     f.write("hi....!,Hello,This is the Test File")

# with open("C:/Users/upend/OneDrive/Documents/test.txt","a") as f:
#     f.write("\nAdded to the second line")
# with open("C:/Users/upend/OneDrive/Documents/test.txt","r") as f:
#     print(f.read())

# import os
# file_path="C:\\Users\\upend\\OneDrive\\Documents\\test.txt"

# if os.path.exists(file_path):
#     os.remove(file_path)
#     print("Deleteed successfully................!")
# else:
#     print("file not found.....!")

# with open(r"C:\Users\upend\OneDrive\Documents\file.txt","w") as x:
#     x.write("Hello , this is the my txt file .........!")

import os
path="C:\\Users\\upend\\OneDrive\\Documents\\Desktop\\My_Python\\file.txt"

if os.path.exists(path):
    os.remove(path)
    print(" the file is deleted succesfully.........✅")
else:
    print("File doesnot exists.......❌")



