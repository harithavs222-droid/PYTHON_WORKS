class shape:

    name:str
    edge:int

    def __init__(self,name,edge):
       
        self.name=name
        self.edge=edge

class square(shape):

    def display_square(self):
        print(self.name,self.edge)

square_instance=square("square",3)
square_instance.display_square()