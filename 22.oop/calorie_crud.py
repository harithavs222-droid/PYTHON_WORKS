class CalorieTracker:

    def __init__(self):

        self.foodlogs=[]

    def add_foodlogs(self,**log):

        self.foodlogs.append(log)

        print("foodlogs added")

    def list_foodlogs(self):
        print(self.foodlogs)

    def update_foodlogs(self,id=None,**log):

        logs=[f for f in self.foodlogs if f["id"]==id ][0]

        logs.update(log)
        print(log)

        print("foodlogs updated")

    def retrive_foodlogs(self,id=None):

        food=[ f for f in self.foodlogs if f["id"]== id][0]
        print(food)

    def destroy_foodlog(self,id=None,):

        log=[f for f in self.foodlogs if f["id"]==id][0]
        self.foodlogs.remove(log)
        print(log)

    def update_foodlogs(self,id=None,**log):

        logs=[ f for f in self.foodlogs if f ["id"]==id][0]
        logs.update(log)
        print("foodlogs has been updated")


CalorieTracker_instance=CalorieTracker()
CalorieTracker_instance.add_foodlogs(id=1,title="idli",meal_type="breakfast",calorie=180)
CalorieTracker_instance.add_foodlogs(id=2,title="dosa",meal_type="breakfast",calorie=140)
CalorieTracker_instance.add_foodlogs(id=3,title="puttu",meal_type="breakfast",calorie=160)
CalorieTracker_instance.add_foodlogs(id=4,title="meals",meal_type="lunch",calorie=200)
CalorieTracker_instance.list_foodlogs()
CalorieTracker_instance.retrive_foodlogs(id=3)
CalorieTracker_instance.update_foodlogs(id=1,title="porotta",meal_type="breakfast",calorie=150)
CalorieTracker_instance.list_foodlogs()
CalorieTracker_instance.destroy_foodlog(id=4)
CalorieTracker_instance.update_foodlogs(id=3,title="dessert",meal_type="brunch",calorie=300)
CalorieTracker_instance.list_foodlogs()


# add ---> post
# update ---> put
#  list ---> get
# retrive ---> retrive
# remove ---> delete


