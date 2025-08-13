
# f = open('ashik.txt','r')
# # f.write("ashik")
# print(f.read())
# f.close()

# import os
# os.remove("ashik.txt")




                                            # TASK


# file create and add details


import os
choice=int(input("enter a choice"))
num=input("enter a name")
if choice==1:
    try:
        age=int(input("enter a number"))
        blood=input("enter the group")
        f=open(f"{num}"+".txt","x")
        f.write(f"{age}\n{blood}")
        f.close()
    except:
        print("this file already exist")
elif choice==2:
    try:
        f=open(f"{num}"+".txt","r")
        print(f.read())
        f.close()
    except:
        print("file not exist")
elif choice==3:
    try:
        os.remove(f"{num}.txt")
    except:
        print("file not exist")



























