class Mother:

    def dance(self):
        print("mother dancing skills")

class Father:

    def coding(self):
        print("father coding skills")
    
class Child(Mother,Father):
    def sleeping(self):
        print("sleeping skills")

child_instance=Child()
child_instance.sleeping()
child_instance.coding()
child_instance.dance()
