class sport:
    def __init__(self,name):

        self.name=name

class cricket(sport):

    def __init__(self,name,players,format):
        super().__init__(name)
        self.players=players
        self.format=format

    def display_cricket(self):

        print(self.name,self.players,self.format)

cricket_instance= cricket("cricket",11,"od1")
cricket_instance.display_cricket()