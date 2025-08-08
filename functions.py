
def Greeting(name, age, address):
    greet = "Hi " + name
    greet = greet + (" Your age is" + age)
    greet = greet + (" Your address is" + address)
    return greet

myname, age, address = input(" Enter your name, age and address: ").split()
print(Greeting(myname, age, address))