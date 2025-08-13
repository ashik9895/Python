import pymongo
MyClient = pymongo.MongoClient("mongodb://localhost:27017")
mydb = MyClient["user"]
department_col = mydb["department"]
doctor_col = mydb["Doctor"]
reg_col=mydb["registration"]
booking_col=mydb["booking"]
# print("1 - Insert Department\n2 - Insert Doctor")
print("1-For booking press 1")
choice = int(input("Enter your choice: "))
if choice==1:
    print("are you a new patient")
    choice=int(input(" if yes press 2\n if NO  press 3"))
    if choice==2:
        id=int(input("enter your new id"))
        name=input("enter your name")
        age=int(input("enter your age"))
        ph_no=int(input("enter your phone number"))
        reg_data={"_id":id,"name":name,"age":age,"ph.no":ph_no}
        reg_col.insert_one(reg_data)
    elif choice==3:
        reg_id=int(input("enter your registered id"))
        data=reg_col.find_one({"_id":reg_id})
        if not data:
            print("this id not exist")
            exit()
        else:
            print("Your details")
            print(data)
        print("Which Department's doctor do you need")
        value=department_col.find()
        for i in value:
            print(i)
        dept_id=int(input("enter department_id"))
        if dept_id not in value:
            print("this department id not exist")
            exit()
        else:
            print("Which doctor you want to see")
            values=doctor_col.find({"dept_id":dept_id})
            for i in values:
                print(i)

        doc_id=int(input("enter doctor id"))
        data=doctor_col.find_one(doc_id)
        if not data:
            print("this id is not correct")
            exit()
        else:
            value1 = {"reg_id": reg_id, "dept_id": dept_id,"doc_id":doc_id}
            booking_col.insert_one(value1)
            print("booking completed")










