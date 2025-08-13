import mysql.connector
import datetime
mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="9895",
  database='my_db1'
)

mycursor = mydb.cursor()
# mycursor.execute("create table transaction(trans_id int auto_increment primary key,acc_no int,transaction_type varchar(200),date datetime,money int,foreign key(acc_no) references bank(acc_no))")
def transactions(acc_no,transaction_type,money):
    date=datetime.date.today()
    mycursor.execute("insert into transaction(acc_no,transaction_type,date,money)values(%s,%s,%s,%s)",(acc_no,transaction_type,date,money))
    mydb.commit()
#mycursor.execute("create table bank(acc_no int auto_increment primary key,acc_name varchar(100),ph_no varchar(10),acc_balance bigint default 0) auto_increment=100")
print("1-create_account\n2-balance_enquiry\n3-deposit_amount\n4-withdraw\n5-money_transfer\n6-transaction history")
choice=int(input("enter your choice"))
if choice==1:
    name=input("enter the acc_name")
    ph=input("enter the ph_no")
    mycursor.execute("insert into bank(acc_name,ph_no)value(%s,%s)",(name,ph))
    mydb.commit()
elif choice==2:
    acc_no=int(input("enter your account_number"))
    mycursor.execute(f"select acc_no,acc_balance from bank where acc_no={acc_no}")
    value = mycursor.fetchone()
    print(value)
    if value is None:
        exit("this account is not exist")
elif choice==3:
    acc_no=int(input("enter your account_number"))
    amount=int(input("enter your amount"))
    mycursor.execute(f"update bank set acc_balance=acc_balance+{amount} where acc_no={acc_no}")
    mydb.commit()
    transactions(acc_no,'deposit',amount)
elif choice==4:
    acc_no=int(input("enter your account_number"))
    amount=int(input("enter withdraw amount"))
    mycursor.execute(f"select acc_balance from bank where acc_no={acc_no}")
    value=mycursor.fetchone()
    if value[0]>=amount:
        mycursor.execute(f"update bank set acc_balance=acc_balance-{amount} where acc_no={acc_no}")
        mydb.commit()
        transactions(acc_no,'withdraw',amount)
        print("withdraw successfully")
    else:
        print("insufficient balance")
    print("a-view_balance\nb-cancel")
    choice=(input("enter your choice"))
    if choice=='a':
            mycursor.execute(f"select acc_balance from bank where acc_no={acc_no}")
            value=mycursor.fetchone()
            print(value)
    elif choice=='b':
        exit()
elif choice==5:
    my_acc_no=int(input("enter your account number"))
    transfer_acc=int(input("enter transfers account number"))
    amount=int(input("enter amount"))
    mycursor.execute(f"select acc_balance from bank where acc_no={my_acc_no}")
    value=mycursor.fetchone()
    if value[0]>=amount:
        mycursor.execute(f"update bank set acc_balance=acc_balance-{amount} where acc_no={my_acc_no} ")
        mycursor.execute(f"update bank set acc_balance=acc_balance+{amount} where acc_no={transfer_acc}")
        mydb.commit()
        transactions(my_acc_no,'transfer',amount)
        transactions(transfer_acc,'recieved',amount)
        print("transaction successfully")
    else:
     print("thaangalude accountil nayaa paisa illa")
elif choice==6:
     acc_no=int(input("enter your account number"))
     mycursor.execute(f"select * from transaction where acc_no={acc_no}")
     value=mycursor.fetchall()
     for i in value:
      print(i)




