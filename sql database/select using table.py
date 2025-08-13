# import mysql.connector
# mydb = mysql.connector.connect(
#   host="localhost",
#   user="root",
#   password="9895",
#   database='my_db1'
# )
#
# mycursor = mydb.cursor()
# mycursor.execute("select * from student")
# value=mycursor.fetchone()
# print(value)

    # DISPLAY MULTIPLE RECORD

import mysql.connector
mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="9895",
  database='my_db1 '
)

mycursor = mydb.cursor()
mycursor.execute("select * from student")
value=mycursor.fetchall()
for i in value:
    print(i)