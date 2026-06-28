""" object oriented programming """

'  its way of programming that allows us to bring real world entities into programming using class and objects  '


class AItool:
  name:str

  vendor:str

  model:str
    

  def chat(self):
     
     print("AItool chatting...")

  def image_generating(self):
   
   print("AItool image_generating....")


gpt = AItool

gpt.chat()
gpt.image_generating()


claude = AItool
 
claude.chat()
claude.image_generating()


