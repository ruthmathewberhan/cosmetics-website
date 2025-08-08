# accept a user input data , and display the mesage

# here I am accepting user infromtion for my users
try:
    myName  , myAddress = input("Please enter your name and your address : ").split()
    myAge = int(input("Please enter your age : "))
    if myAge < 0:  # parsing or converting a strinBejelg to an int dta type
        print("Age is not a negetive value")
    else:
        realAge = myAge + 5
        print("********************************")
        print("********************************")
        print("Your name is: ", myName)
        print("Your age is: ", realAge)
        print("Your address is: ", myAddress)
        print("********************************")
        print("********************************")
except ValueError:
    print("There has been a error while running this program")
