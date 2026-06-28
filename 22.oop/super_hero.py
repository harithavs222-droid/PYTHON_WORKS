class SuperHero:

    name:str
    powers:str
    universe:str

    def __init__(self,name,powers,universe):


        self.name=name
        self.powers=powers
        self.universe=universe

    def display_attrs(self):
     print(self.name,self.powers,self.universe)

hero_instance1= SuperHero("spider","webshooter","mcu")
hero_instance2= SuperHero("ironman","fly","mcu")
hero_instance1.display_attrs()
hero_instance2.display_attrs()
