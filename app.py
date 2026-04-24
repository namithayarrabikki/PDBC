import mysql.connector

db=mysql.connector.connect(
host="localhost",
user="root",
password="mamatha@245",
database="sms"
)
print(db)
print(" db connected Successfully...")

cursor=db.cursor()

cursor.execute(
"""
create table if not exists student (
id int primary key,
name varchar(50) not null,
age int ,
Email varchar(30) not null
)

"""
);
print("Table is created!")

def student_add():
    id=int(input("Enter your id:"))
    name=input("Enter your name:")
    age=int(input("Enter your age:"))
    email=input("Enter your Email:")
    query="insert into student(id,name,age,email) values(%s,%s,%s,%s)"
    values=(id,name,age,email)
    cursor.execute(query,values)
    db.commit()
    print("Student Add Successfully!")

def student_view():
    cursor.execute("select * from student")
    records=cursor.fetchall() # fetchone
    for i in records:
        print(i)
  

def student_update():
    id=int(input("Enter id:"))
    name=input("Enter name:")
    query="update student set name=%s  where id=%s "
    values=(name,id)
    cursor.execute(query,values)
    print("Student Updates Succesfully!")
    db.commit


def student_delete():
    id=int(input("Enter id:"))
    query="delete from student where id=%s"
    value=(id,)
    cursor.execute(query,value)
    db.commit
    print("student deleted successfully!")


while True:
   print("\n ***STUDENT MANAGEMNET SYSTEM***")
   choice=("1.Add student  2.view student  3.update student  4.delete student ")
   print(choice)
   choose=input("enter your choice here:")
   if choose=='1':
       student_add()
       student_view()
   elif choose=='2':
       student_view()
   elif choose=='3':
       student_update()
       student_view()
   elif choose=='4':
       student_delete()
       student_view()
       break
   else:
       print("invalid choice")
