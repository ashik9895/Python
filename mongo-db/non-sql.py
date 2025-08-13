import pymongo
MyClient=pymongo.MongoClient("mongodb://localhost:27017")
mydb=MyClient["user"]
mycol=mydb["user_col"]
# mydict={"name":"ashik","dept":"python"}
# mycol.insert_one(mydict)
# mydict=[{"_id":101,"name":"adarsh","dept":"python"},{"_id":102,"name":"athul","dept":"python"}]
# mycol.insert_many(mydict)

# fetch data

data=mycol.find()
for i in data:
    print(i)

# data=mycol.find_one()
# print(data)

        # delete

# mycol.delete_one({"_id":101})

# update

# old={"name":"athul"}
# new={"$set":{"name":"jithu"}}
# mycol.update_one(old,new)