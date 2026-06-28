def add(*args):

    print(args)

add(10)
add(10,20)
add(10,20,30)


# * argument will accept any number of parameter as tuple

def display_student(**kwargs):

    print(kwargs["name"])
    print(kwargs["course"])

display_student(roll=123,name="riya",course="django")


## ** accept as dictionary