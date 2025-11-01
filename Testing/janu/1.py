# To print digits to words
def Words(number):
    for num in number:
        print(my_dict[num],end=' ')
my_dict={
    '1':"one",'2':"Two",'3':"Three",'4':"Four",'5':"Five",'6':"Six",'7':"Seven",'8':"Eight",'9':"Nine",'0':"Zero"
}    
number=input("Enter a Number in string Format:")
Words(number)