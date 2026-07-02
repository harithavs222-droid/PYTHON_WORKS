from mysql.connector import connect
connection=connect(               # step 1 
    host="localhost",
    user="root",
    password="Password12345",
    database="trainer_log_db")

print(connection)

cursor=connection.cursor()


query="insert into work_logs(batch,topic,trainer)values(%s,%s,%s)"

data_values=("javascript","framework","sajay")

cursor.execute(query,data_values)

connection.commit()

print("record inserted")

