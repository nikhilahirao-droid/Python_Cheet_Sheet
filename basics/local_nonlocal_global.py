# Local Variable 

def test():
    x = 10

test()
# print(x)       # NameError


# Global varaible 

x = 10

def test():
    print(x)

test()



# ORRRR Glbal can be writeen as:

x = 10

def test():
    global x
    x = 20

test()
print(x)



# nonlocal
#"Use the outer function's variable, don't create a new local one."

