# a=5
# for i in range(a):
#     print('*'*(i+1))


# a=6
# for i in range(a,-1,-1):
#      print('*'*(i-1))

# a=5
# for i in range(a):
#      print(' '*(a-i)+'*'*i)

# a=6
# for i in range(a):
#     print(' '*(a-i)+'*'*((2*i)+1))



# pyramid



# a=6
# for i in range(a):
#         print(' ' * (a-i) + '*' * ((2 * i) + 1))
# for i in range(a,-1,-1):
#     print(' '*(a-i)+'*'*((2*i)+1))

# frame of pyramid


# #
# a=6
# for i in range(a):
#     if i==0:
#         print(' '*(a-i)+'*')
#     else:
#         print(' ' * (a - i) + '*' + ' '* ((2 * (i - 1)) + 1) + '*')



# frame of diamond



# a=6
# for i in range(a):
#     if i==0:
#         print(' '*(a-i)+'*')
#     else:
#         print(' ' * (a - i) + '*' + ' '* ((2 * (i - 1)) + 1) + '*')
# for i in range(a,-1,-1):
#     if i==0:
#         print(' '*(a-i)+'*')
#     else:
#         print(' ' * (a - i) + '*' + ' '* ((2 * (i - 1)) + 1) + '*')


# #
# i=0
# while i<7:
#     i=i+1
#     if i%2==0:
#         print("8"*i)
#     elif i%2==1:
#         print("8"*(i*2))



# i=1
# while i<=10:
#     if i==2 or i%2!=0 and i>1:
#         print("*"*(i+1))
#     else:
#         print("*"*i)
#     i=i+1



def prime(num):
    if num==1:
        return False
    elif num>1:
        for i in range(2,num):
            if num%i==0:
                return False
    return True
list=[11,6,9,3,16,2]
b=[]
for i in list:
    if prime(i):
        list.remove(i)
print(list)

