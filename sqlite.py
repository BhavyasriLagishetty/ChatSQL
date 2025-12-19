import sqlite3

connection=sqlite3.connect("student.db")


cursor=connection.cursor()


table_info="""
create table STUDENT(NAME VARCHAR(25),CLASS VARCHAR(25),
SECTION VARCHAR(25),MARKS INT)
"""

cursor.execute(table_info)


cursor.execute('''Insert Into STUDENT values('Bhavya Sri','Data Science','A',100)''')
cursor.execute('''Insert Into STUDENT values('Srija','Data Science','B',90)''')
cursor.execute('''Insert Into STUDENT values('Amala','Data Science','A',86)''')
cursor.execute('''Insert Into STUDENT values('Aishwarya','DEVOPS','A',50)''')
cursor.execute('''Insert Into STUDENT values('kavya','DEVOPS','A',35)''')

print("The inserted records are")
data=cursor.execute('''Select * from STUDENT''')
for row in data:
    print(row)


connection.commit()
connection.close()
