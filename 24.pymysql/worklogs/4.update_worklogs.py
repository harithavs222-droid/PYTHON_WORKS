from mysql.connector import connect
connection=connect(
    host="localhost",
    user="root",
    password="Password12345",
    database="trainer_log_db"
)

print(connection)

cursor=connection.cursor()

query="update work_logs set batch = %s where id = %s"

values =("python django",2)

cursor.execute(query,values)

connection.commit()

print("updated")



