import mysql.connector
mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="9895"
)

mycursor = mydb.cursor()
mycursor.execute("create database my_db1")