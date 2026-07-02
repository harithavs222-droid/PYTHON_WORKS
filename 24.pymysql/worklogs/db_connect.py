from mysql.connector import connect
connection=connect(
    host="localhost",
    user="root",
    password="Password12345",
    database="trainer_log_db"
)
print(connection)