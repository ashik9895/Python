import pymongo
MyClient=pymongo.MongoClient("mongodb://localhost:27017")
mydb=MyClient["user"]
mycol=mydb["user"]
print("1-create document\n2-display document\n3-update document\n4-delete document")
choice=int(input("enter your choice"))
if choice==1:
    id=int(input("enter your id"))
    name=input("enter your name")
    dept=input("enter your dept")
    mydict={"_id":f"{id}","name":f"{name}","dept":f"{dept}"}
    mycol.insert_one(mydict)
elif choice==2:
    id=int(input("enter your id"))
    data = mycol.find_one(f"{id}")
    print(data)
elif choice==3:
    print("a-edit name\nb-edit dept")
    choice=(input("enter your choice"))
    if choice=='a':
        id=int(input("enter your id"))
        old_name = input("enter your old_name")
        new_name = input("enter your new_name")
        old={"_id":f"{id}","name":f"{old_name}"}
        new={"$set":{"_id":f"{id}","name":f"{new_name}"}}
        mycol.update_one(old,new)
    if choice=='b':
        id=int(input("enter your id"))
        old_dept=input("enter your old dept")
        new_dept=input("enter your new dept")
        old = {"_id": f"{id}", "dept": f"{old_dept}"}
        new = {"$set": {"_id": f"{id}", "dept": f"{new_dept}"}}
        mycol.update_one(old, new)
if choice==4:
    id=int(input("enter your id"))
    mycol.delete_one({"_id":f"{id}"})


