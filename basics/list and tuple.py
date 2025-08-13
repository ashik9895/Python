# LIST

# a=['bmw','porcshe','bently','meclarin','r34']
# a.append('cherry')
# print(a)


# a=['bmw','porcshe','bently','meclarin','r34']
# a.insert(3,'cherry')
# print(a)


# a=['bmw','porcshe','bently','meclarin','r34']
# a.remove('bently')
# print(a)


a=['bmw','porcshe','bently','meclarin','r34']
a.pop(2)
print(a)


# tupple

# a=('bmw','porcshe','bently','meclarin','r34')
# b=list(a)
# b.append('supra')
# c=tuple(b)
# print(c)

# a=('bmw','porcshe','bently','meclarin','r34')
# b=list(a)
# b.insert(2,'golf')
# c=tuple(b)
# print(c)


# a=('bmw','porcshe','bently','meclarin','r34')
# b=list(a)
# b.remove('meclarin')
# c=tuple(b)
# print(c)

# a=('bmw','porcshe','bently','meclarin','r34')
# b=list(a)
# b.pop(2)
# c=tuple(b)
# print(c)



                                            #TASK USING LIST


# sum of even number using list

# a=[1,2,3,4,5,6,7,8,9,10,11,12]
# sum=0
# for i in a:
#     if i%2==0:
#         sum=sum+i
# print(sum)


 # enter the number and add to  the list
#

# b=[]
# for i in range(10):
#     num=input("enter a number")
#     b.append(int(num))
# print(b)

# replace the odd number as &

a=(1,2,3,4,5,6,7,8,9,10)
b=list(a)
for i in range(len(b)):
    if b[i]%2!=0:
        b[i]='&'
        c=tuple(b)
        print(b)

# print largest number from the list

#
# a=[1,2,3,4,5,10,6,7,8,9]
# n=a[0]
# for i in a:
#     if i>=n :
#         n=i
# print(n)



# factorial

# #
# a=int(input("enter a number"))
# i=1
# sum=1
# while i<=a:
#     sum=sum*i
#     i=i+1
# print(sum)

# largest and second largest



# a=[1,2,3,7,4,5,9,8,6]
# a.sort()
# print(a[-8])
# print(a[-7])


# replace all odd with & print reverse the list

#
# a=[1,2,3,7,4,5,9,8,6]
# b=[]
# for i in range(len(a)):
#     if a[i]%2!=0:
#         a[i]='&'
#         continue
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])
# print(b)

# sum of list element except even which divisible by 3


# a=[1,2,3,7,4,5,9,8,6,12]
# sum=0
# for i in range(len(a)):
#     if i%3==0 and i%2==0:
#         continue
#     sum=sum+i
# print(sum)

# replace multiple of 7 with % and multiple of 2 with@

# a=(1,2,3,7,4,5,9,8,6,14,21)
# b=list(a)
# for i in range(len(b)):
#     if b[i]%7==0:
#         b[i]='%'
#     elif b[i]%2==0:
#          b[i]='@'
# c=tuple(b)
# print(c)

# count unique number

# a=[1,2,3,2,4,3,5,6,7,7,9]
# b=[]
# for i in a:
#         if i not in b:
#             b.append(i)
#             c=len(b)
# print(c)

# remove repeat number

# a=[1,2,3,2,4,3,5,6,7,7,9]
# b=[]
# for i in a:
#     if i not in b:
#         b.append(i)
# print(b)
#


# doctors earning

# sum=0
# total=0
# for i in range(1,6):
#     num=int(input("enter the age"))
#     if num<17:
#         print(200)
#         sum=sum+200
#     elif num>17 and num<40:
#         print(400)
#         sum=sum+400
#     elif num>40:
#         print(300)
#         sum=sum+300
# total=total+sum
# print(total)


# second largest number

# a=[1,2,3,12,4,5,10,6,7,8,9]
# large=a[0]
# second=0
# for i in a:
#     if i>large:
#         second=large
#         large=i
#     elif i!=large and i>second:
#         second=i
# print(large)
# print(second)

# mumber before target number


# a=[1,2,3,4,5,6,7,8,9]
# large=a[0]
# second=0
# target=int(input("enter a number"))
# for i in a:
#     if i>large:
#         second=large
#         large=i
#         if large==target:
#             break
# print(second)


# target number

# a = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# sum=0
# target=int(input("enter a number"))
# for i in a:
#     if i<target:
#         sum=i
# print(sum)



# count the number if the count is even then print the count
#
# list=[203,13,46,75,456,246,18,1235,123456]
# count=0
# for i in list:
#     if len(str(i))%2==0:
#         count=count+1
# print(count)


# reverse the list

# a=[1,2,3,7,4,5,9,8,6,14,21]
# b=a[::-1]
# print(b)
