from mysql.connector import connect
connection=connect(               # step 1 
    host="localhost",
    user="root",
    password="Password12345",
    database="trainer_log_db")

cursor=connection.cursor()
query="select * from work_logs where  id = %s"

cursor.execute(query,(2,))

record=cursor.fetchall()

print(record)