import pymongo
MyClient = pymongo.MongoClient("mongodb://localhost:27017")
mydb = MyClient["user"]
department_col = mydb["department"]
doctor_col = mydb["Doctor"]
print("1-add department\n2-add doctor")
choice=int(input("enter your choice"))
if choice==1:
    dept_id = int(input("Enter department ID"))
    dept_name = input("Enter department name")
    dept_data = {"_id": dept_id, "dept": dept_name}
    department_col.insert_one(dept_data)
if choice==2:
    doc_id = int(input("Enter doctor ID"))
    doc_name = input("Enter doctor name")
    dept_id = int(input("Enter department ID for this doctor"))
    data= department_col.find_one({"_id": dept_id})
    if data:
        doctor_data = {"_id": doc_id, "doctor": doc_name, "dept_id": dept_id}
        doctor_col.insert_one(doctor_data)
        print("Doctor inserted successfully")
    else:
        print("Department id not exist")