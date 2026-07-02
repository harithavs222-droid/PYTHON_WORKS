
# get => list
# post=>create
# put=>update
# delete=>delete
# retrieve=>detail



from mysql.connector import connect

class Books:

    def __init__(self):

        self.connection=connect(
            host="localhost",
            user="root",
            password="Password12345",
            database="library_db"
        )

    def get(self):

        self.cursor=self.connection()
        query="select * from books"
        self.cursor.execute(query)
        self.cursor.execute(query)

        records = self.cursor.fetchall()

        print(records)

    def post(self,**kwargs):
        self.cursor=self.connection()
        query="insert into books(title,author,genre,isbn,price)values(%s,%s,%s,%s,%s)"
        values=[v for v in kwargs.values()]
        self.cursor.execute(query,values)
        self.connection.commit()
        print("record submitted")

    def retrieve(self,id=None):

        self.cursor = self.connection.cursor()

        query = "select * from books where id = %s"

        values=(id,)

        self.cursor.execute(query,values)

        record = self.cursor.fetchone()

        print(record)


    def delete(self,id=None):

        query = "delete from books where id = %s"

        values = (id,)

        self.cursor = self.connection.cursor()

        self.cursor.execute(query,values)

        self.connection.commit()

        print("record deleted")

    
    def put(self,id=None,**kwargs):

        self.cursor = self.connection.cursor()

        place_holder = ""

        for k in kwargs.keys():

            place_holder += k+"=%s,"

        place_holder = place_holder.rstrip(",")

        query = f"update books set {place_holder} where id = %s"

        values = [v for v in kwargs.values()]

        values.append(id)

        self.cursor.execute(query,values)

        self.connection.commit()

        print("record inserted")
        



        


book_instance=Books()
book_instance.get()
book_instance.post(title="Harrypotter",author="jk_rowling",genre="fantacy",isbn=9781,price=1700)
