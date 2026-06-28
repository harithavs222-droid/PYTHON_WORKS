class Employee:

    def __init__(self,name,id,department):
        self.name=name
        self.id=id
        self.department=department

    def display(self):
        print(self.name,self.id,self.department)

class  Developer(Employee):

    def __init__(self,name,id,department,language,frame_work):

          super().__init__(name,id,department)

          self.language=language

          self.frame_work=frame_work

    def display_develop(self):
        print(self.name,self.id,self.department,self.language,self.frame_work)

developer_instance=Developer("riya","100","developer","python","django")

developer_instance.display_develop()
