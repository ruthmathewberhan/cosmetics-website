#  to create a simple calculator that accepts two numbers and an operation, the perefirms the cmputation

num1 , num2 = float(input("Enter two numbers: ").split())
operator = input("Enter the operation to be performed: ")

if operator == 'sum':
    print("Result" , num1 + num2)
elif operator == "substraction"