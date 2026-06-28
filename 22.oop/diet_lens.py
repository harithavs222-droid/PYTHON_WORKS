class DietLens:

    def __init__(self,name,age,height,weight,gender):

        self.name=name
        self.age=age
        self.height=height
        self.weight=weight
        self.gender=gender
        self.food_log=list()

    def display_attrs(self):
        print(self.name,self.age,self.height,self.weight,self.gender)   

    def add_food_log(self,name=None,calorie=None,meal_type=None):
        self.food_log.append({"name":name,"calorie":calorie,"meal_type":meal_type})

    
    def list_food_log(self):
        print(self.food_log)

    def summary(self):

        all_calories=[log["calorie"]for log in self.food_log]
        print(sum(all_calories))


        meal_summary ={}

        for log in self.food_log:

            meal_type=log["meal_type"]

            calorie=log["calorie"]

            if meal_type in meal_summary:

                meal_summary[meal_type]+=calorie

            else:
                meal_summary[meal_type]=calorie
        print("meal summay",meal_summary)


diet_lens_instance = DietLens("riya",25,160,50,"female")
diet_lens_instance1 = DietLens("raya",26,160,50,"female")

diet_lens_instance.display_attrs()

diet_lens_instance.add_food_log(name="dosa",calorie=180,meal_type="break_fast")
diet_lens_instance.add_food_log(name="rice",calorie=200,meal_type="lunch")
diet_lens_instance.add_food_log(name="puttu",calorie=180,meal_type="break_fast")
diet_lens_instance.add_food_log(name="rice",calorie=200,meal_type="lunch")

diet_lens_instance.list_food_log()
diet_lens_instance.summary()
