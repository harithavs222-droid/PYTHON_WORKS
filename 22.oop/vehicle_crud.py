class UsedVehicle:
     
     def __init__(self):
          
          self.usedvehicles=[]

          self.expensess=[]

          self.leads=[]

     def post_usedvehicles(self,**usedvehicles):
          
          self.usedvehicles.append(usedvehicles)

     def get(self):
          print(self.usedvehicles)

     def put_vehcles(self,id=None,**expensess):
          
          vehicles=[ v for v in self.usedvehicles if UsedVehicle ["id"]==id][0]

          vehicles.update(self.usedvehicles)

          print("vehicle  updated")






    


Usedvehicle_instance=UsedVehicle()
Usedvehicle_instance.post_usedvehicles(id=1,name="car",owner_type="single",running_km=2000,location="thrissur")
Usedvehicle_instance.post_usedvehicles(id=2,name="bike",owner_type="single",running_km=1800,location="kochi")
Usedvehicle_instance.post_usedvehicles(id=3,name="jeep",owner_type="single",running_km=1400,location="vadakara")
Usedvehicle_instance.post_usedvehicles(id=4,name="scooter",owner_type="single",running_km=17000,location="krishnapuraam")

Usedvehicle_instance.get()
Usedvehicle_instance.put(id=2,name="lorry",owner_type="single",running_km=2600,location="kozhikode")
Usedvehicle_instance.get()