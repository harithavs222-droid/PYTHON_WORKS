from mysql.connector import connect
connection=connect(               # step 1 
    host="localhost",
    user="root",
    password="Password12345",
    database="trainer_log_db")

print(connection)

# step 2 create a cursor object 

cursor=connection.cursor()

# step3 query

query="select * from work_logs"

#  step4 execute query

cursor.execute(query)


rows=cursor.fetchall()
print(rows)



query="insert into work_logs(batch,topic,trainer)values(%s,%s,%s,)"
values=("pydjango april","python-mysql","sajay")

cursor.execute(query,values)

connection.commit()

print("record inserted")