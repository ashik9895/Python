# import math
# print(math.factorial(6))


# import math
# print(math.comb(8,2))

# import math
# print(math.sqrt(16))


#
# import datetime
# print(datetime.datetime.now())



# import random
# print(random.randint(3,8))

# stone paper sissor

                                      # TASK


import random
print("1-stone\n2-paper\n3-sissor")
choice=int(input("enter a choice"))
computer=random.randint(1,3)
print(computer)
if choice==computer:
    print("draw")
elif choice==1 and computer==2:
    print("computer win")
elif choice==2 and computer==1:
    print("you win")
elif choice==1 and computer==3:
    print("you win")
elif choice==3 and computer==1:
    print("computer win")
elif choice==2 and computer==3:
    print("computer win")
elif choice==3 and computer==2:
    print("you win")
else:
    print("invailed choice")



