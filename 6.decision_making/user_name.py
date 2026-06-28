db_user="django123"

user_name=input("user_name.......")

print(db_user==user_name)


db_user = "django@123" 
db_password="password@123"

user_name = input("enter user name ")
password=input("enter password ")

if db_user==user_name and db_password==password:
    print("access grant")
else:
    print("acessdenied")
    