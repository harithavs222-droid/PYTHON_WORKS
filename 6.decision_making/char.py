char=input("enter your character:")
if char.isalpha():
   print("Alphabet")
elif char.isdigit():
   print("Digit")
elif not char.isalnum():
   print("special character")