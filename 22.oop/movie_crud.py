class Movie:

    def __init__(self):

        self.filims=[]

    def add_movie(self,**kargs):
        self.filims.append(kargs)

        print("movies has be added")

    def list_movie(self):

        print(self.filims)

    def retrive_movie(self,id=None):

        data =[ m for m in self.filims if m ["id"]== id]

        print(data)

    def update_movie(self,id=None,**kwargs):

        movie=[m for m in self.filims if m["id"]==id][0]
        movie.update(kwargs)
        print("movies updated")

    def delete_movie(self,id=None):


       movie=[m for m in self.filims if m ["id"]==id][0]
       self.filims.remove(movie)
       print("movies has been deleted..... ")


    

movie_instance = Movie()
movie_instance.add_movie(id=1,title="kgf",genere="action",language="kannada",runtime=160)
movie_instance.add_movie(id=2,title="vaazha",genere="comedy",language="malayalam",runtime=120)
movie_instance.add_movie(id=3,title="drishyam",genere="thriller",language="malayalam",runtime=140)

movie_instance.list_movie()
movie_instance.retrive_movie(id=2)
movie_instance.update_movie(id=3,genere="action",language="kannda",runtime=180)
movie_instance.delete_movie(id=2)
movie_instance.list_movie()