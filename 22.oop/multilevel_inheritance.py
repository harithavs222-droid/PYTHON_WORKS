class Grandparent:

    def properties(self):
        print("grand parent properties.....")

class Parent(Grandparent):

    def house(self):
        print("parent house.....")

class child(Parent):

    def social_media_account(self):
        print("child social media account")

child_instance=child()
child_instance.social_media_account()
child_instance.house()
child_instance.properties()
