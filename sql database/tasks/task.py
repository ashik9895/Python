

import mysql.connector
mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="9895",
  database='my_db1'
)

mycursor = mydb.cursor()
print("1-create_table\n2-add details\n3-display details\n4-edit_details\n5-delete_details\n6-delete a table\n7-delete column in the table")
choice=int(input("enter your choice"))
if choice==1:
    try:
        table=input("enter table name")
        mycursor.execute(f"create table {table}(std_id int auto_increment primary key,std_name varchar(100),age int,std_class varchar(10))")
    except:
        print("this table is already exist")
if choice==2:
    try:
        table=input("enter the table_name")
        name=input("enter a name")
        age=int(input("enter the age"))
        std_class=input("enter your class")
        mycursor.execute(f"insert into {table}(std_name,age,std_class) values(%s,%s,%s)",(name,age,std_class))
        mydb.commit()
    except:
        print("This id is not exist")

elif choice==3:
    try:
        table=input("enter the table name")
        id=int(input("enter your id"))
        mycursor.execute(f"select * from {table} where std_id={id}")
        value=mycursor.fetchone()
        print(value)
    except:
        print("This id is not exist")
elif choice==4:
        table=input("enter tha table_name")
        id=int(input("enter your id"))
        mycursor.execute(f"select * from {table} where std_id={id}")
        value = mycursor.fetchone()
        print(value)
        if value is None:
            exit("This id is not exist")
        print("a-change_name\nb-change_age,\nc-change_class")
        choice = input("enter your choice")
        if choice=='a':
            new_name = (input("enter your new_name"))
            mycursor.execute(f"update {table} set std_name=%s where std_id=%s",(new_name,id))
            mydb.commit()
        if choice=='b':
            new_age = (input("enter your new_age"))
            mycursor.execute(f"update {table} set age=%s where std_id=%s",(new_age,id))
            mydb.commit()
        if choice=='c':
            new_class = (input("enter your new_class"))
            mycursor.execute(f"update {table} set std_class=%s where std_id=%s",(new_class,id))
            mydb.commit()
elif choice==5:
    try:
        table=input("enter the table_name")
        id=int(input("enter your id"))
        mycursor.execute(f"select * from {table} where std_id={id}")
        value = mycursor.fetchone()
        print(value)
        print("x-delete record\ny-exit record")
        choice=input("enter the choice")
        if choice=='x':
            mycursor.execute(f"delete from {table} where std_id={id}")
            mydb.commit()
        if choice=='y':
            exit()
    except:
        print("this id is not exist")
elif choice==6:
    table=input("enter the table_name")
    mycursor.execute(f"drop table {table}")
    mydb.commit()
elif choice==7:
    table=input("enter your table_name")
    column=input("enter column_name")
    mycursor.execute(f"alter table {table} drop column {column}")
    mydb.commit()