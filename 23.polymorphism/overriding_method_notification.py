class Notification:

    def send(self,message):

        print("sending notification",message)

class Email(Notification):

    def send(self,message):

        print("sending notification via email",message)

class Whatsapp(Notification):

    def send(self,message):

        print("sending notification via whatsapp",message)

email_instance=Email()
email_instance.send("you have an interview tomarrow")

whatsapp_instance=Whatsapp()
whatsapp_instance.send("you have an interview tomarrow")

