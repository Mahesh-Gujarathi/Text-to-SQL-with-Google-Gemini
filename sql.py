import sqlite3 
## sqlite3 comes with inbuild python setup

## connect to sqlite
connection=sqlite3.connect("student.db")

## create a cursor object to insert record,create table, retrive 
cursor=connection.cursor()

## create the table
table_info="Create table STUDENT(Name VARCHAR(25),CLASS VARCHAR(25), SECTION VARCHAR(25), MARKS INT);"

## to execute the above table
cursor.execute(table_info)

 ## Insert some more records

cursor.execute("Insert Into STUDENT values('Krish','Data Science', 'A', 35)")
cursor.execute("Insert Into STUDENT values('Sudhanshu','Data Science', 'B', 50)")
cursor.execute("Insert Into STUDENT values('Darius','Data Analyst', 'A', 86)")
cursor.execute("Insert Into STUDENT values('Mahesh','Data Science', 'B', 100)")
cursor.execute("Insert Into STUDENT values('Sam','DEVOPS', 'C', 97)")
cursor.execute("Insert Into STUDENT values('Yash','DEVOPS', 'B', 90)")

## create the table
table_info1="Create table Teachers(Name VARCHAR(25),CLASS VARCHAR(25), SECTION VARCHAR(25), Age INT);"

## to execute the above table
cursor.execute(table_info1)
## Insert some more records

cursor.execute("Insert Into Teachers values('Babita','Data Science', 'A', 35)")
cursor.execute("Insert Into Teachers values('Jethalal','Data Science', 'B', 50)")
cursor.execute("Insert Into Teachers values('Atmaram','Data Analyst', 'A', 40)")
cursor.execute("Insert Into Teachers values('Krishnan','Data Science', 'B', 42)")
cursor.execute("Insert Into Teachers values('Anjali','DEVOPS', 'C', 45)")
cursor.execute("Insert Into Teachers values('Roshan','DEVOPS', 'B', 37)")


## Display all the records of Students
print("The inserted records of Students are")

data=cursor.execute("SELECT * FROM STUDENT")
for row in data:
    print(row)

## Display all the records of Teachers
print("The inserted records of Teachers are")

data1=cursor.execute("SELECT * FROM Teachers")
for row2 in data1:
    print(row2)

## Close the connection

connection.commit()
connection.close()


