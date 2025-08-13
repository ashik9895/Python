# def my_function(a,b):
#     return(a+b)
# print(my_function(3,5))

# FACTORIAL


# def my_fact(num):
#     if num==1 or num==0:
#         return 1
#     elif num>1:
#         return num *( my_fact(num-1))
# print(my_fact(int(input("enter a number"))))



# odd or even

# def sample(num):
#     if num%2==0:
#         return "even"
#     else:
#         return "odd"
# print(sample(int(input("enter a number"))))




  # CALCULATOR

# def addition(num1,num2):
#     return(num1+num2)
# def substraction(num1,num2):
#     return(num1-num2)
# def multiple(num1,num2):
#     return(num1*num2)
# def divide(num1,num2):
#     return(num1/num2)
# print("1-addition\n2-substraction\n3-multiple\n4-divide")
# choice=int(input("enter a choice"))
# if choice==1:
#     num1=int(input("enter a number"))
#     num2=int(input("enter a number"))
#     print(addition(num1,num2))
# if choice==2:
#     num1=int(input("enter a number"))
#     num2=int(input("enter a number"))
#     print(substraction(num1,num2))
# if choice==3:
#     num1=int(input("enter a number"))
#     num2=int(input("enter a number"))
#     print(multiple(num1,num2))
# if choice==4:
#     num1=int(input("enter a number"))
#     num2=int(input("enter a number"))
#     print(divide(num1,num2))



# AREA OF CIRCLE SQUARE RECTANGLE


# def circle(num):
#     return num*num*3.14
# def square(num):
#     return num*num
# def rectangle(num1,num2):
#     return num1*num2
# print("1-area of circle\n2-area of square\n3-area of rectangle")
# choice=int(input("enter a choice"))
# if choice==1:
#     num=int(input("enter a number"))
#     print(circle(num))
# elif choice==2:
#     num=int(input("enter a number"))
#     print(square(num))
# elif choice==3:
#     num1=int(input("enter a number"))
#     num2=int(input("enter a number"))
#     print(rectangle(num1,num2))


# PRIME

# def prime(num):
#     if num==1:
#         return False
#     elif num>1:
#         for i in range(2,num):
#             if num%i==0:
#                 return False
#     return True
# a=int(input("enter a number"))
# if prime(a):
#     print("prime")
# else:
#     print("not prime")


# PRIME NUM BTW TWO NUMBER
#
# def prime(num):
#     if num==1:
#         return False
#     elif num>1:
#         for i in range(2,num):
#             if num%i==0:
#                 return False
#     return True
# c=[]
# a=int(input("enter a number"))
# b=int(input("enter a number"))
# for i in range(a,b):
#     if prime(i):
#         c.append(i)
# print(c)


  # COMBINATION OF NUMBER


# def number(num):
#     if num==0 or num==1:
#         return 1
#     elif num>1:
#         return num*number(num-1)
# a=int(input("enter a number"))
# b=int(input("enter a number"))
# print(number(a)/(number(b)*(number(a-b))))


# 0dd index of even

# list=[3,2,4,3,6,5,3,6]
# sum=0
# for i in range(len(list)):
#     if i%2==1 and list[i]%2==0:
#          sum=sum+list[i]
# print(sum)

# prime or not


# list=[1,2,3,4,5,6,7,8,9,0]
# def prime(num):
#     if num==1:
#         return False
#     elif num>1:
#         for i in range(2,num):
#             if num%i==0:
#                 return False
#     return True
# def odd():
#     sum=0
#     for x in range(len(list)):
#         if x%2==1 and prime(list[x]):
#             sum=sum+list[x]
#     return sum
# print(odd())


# stone paper sissor game

# def sps(num1,num2):
#     if num1 == num2:
#         return "draw"
#     elif num1 == 1 and num2 == 2:
#         return "computer win"
#     elif num1 == 2 and num2 == 1:
#         return "you win"
#     elif num1 == 1 and num2 == 3:
#         return "you win"
#     elif num1 == 3 and num2 == 1:
#         return "computer win"
#     elif num1 == 2 and num2 == 3:
#         return "computer win"
#     elif num1 == 3 and num2 == 2:
#         return "you win"
#     else:
#         return "invailed choice"
# import random
# print("1-stone\n2-paper\n3-sissor")
# choice=int(input("enter a number"))
# computer=random.randint(1,3)
# print(f"computer:{computer}")
# print(sps(choice,computer))
#



# given name to create and add details and remove file  (file handling)


#
# def file():
#     name=input("enter a name")
#     age = int(input("enter a number"))
#     blood = input("enter the group")
#     f = open(f"{name}" + ".txt", "x")
#     f.write(f"{age}\n{blood}")
#     f.close()
# #
# def details(num):
#     f = open(f"{num}" + ".txt", "r")
#     print(f.read())
#     f.close()
# def remove(num):
#     import os
#     os.remove(f"{num}.txt")
# print("1-create file\n2-read file\n3-remove file")
# choice=int(input("enter a choice"))
# if choice==1:
#     print(file())
# if choice==2:
#     num=input("enter the file")
#     print(details(num))
# if choice==3:
#     num=input("enter the file")
#     print(remove(num))





        
# count the number if the count is even then print the count

#
# list=[203,13,46,75,456,246,18,1235,123456]
# def even():
#     count=0
#     for i in list:
#         if len(str(i))%2==0:
#             count=count+1
#     return count
# def odd():
#     count=0
#     for i in list:
#         if len(str(i))%2==1:
#             count=count+1
#     return count
# print("1-even\n2-odd")
# choice=int(input("enter the choice"))
# if choice==1:
#     print(even())
# elif choice==2:
#     print(odd())


# remove prime from the list

def prime(num):
    if num==1:
        return False
    elif num>1:
        for i in range(2,num):
            if num%i==0:
                return False
    return True
list=[11,6,9,3,16,2]
for i in list:
    if prime(i):
        list.remove(i)
print(list)





