

                  # CREATE TABLE

# import mysql.connector
# mydb = mysql.connector.connect(
#   host="localhost",
#   user="root",
#   password="9895",
#   database='my_db1'
# )
#
# mycursor = mydb.cursor()
# mycursor.execute("create table student(std_id int,std_name varchar(100))")


      # INSERT VALUES


# import mysql.connector
# mydb = mysql.connector.connect(
#   host="localhost",
#   user="root",
#   password="9895",
#   database='my_db1'
# )
#
# mycursor = mydb.cursor()
# mycursor.execute("insert into student values(1,'ashik')")
# mydb.commit()

    # INSERT VALUES USING VARIABLE


import mysql.connector
mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="9895",
  database='my_db1'
)

mycursor = mydb.cursor()
id=int(input("enter id"))
name=input("enter name")
x="insert into student values(%s,%s)"
value=(id,name)
mycursor.execute(x,value)
mydb.commit()





