class Movies:
   
    def __init__(self,title,director,language,genere,runtime):

        self.title=title
        self.director=director
        self.language=language
        self.genere=genere
        self.runtime=runtime

    def display_attrs(self):
       
       print(self.title,self.director,self.language,self.genere,self.runtime)

movie1=Movies("drishyam","jeethu joseph","malayalam","thriller",160)
movie2=Movies("vaazha","savin","malayalam","comedy",140)

movie1.display_attrs()
movie2.display_attrs()
