#Simple Calculato which accepts only numbers and perform simple operations.abs

num1 = float(input("Enter number 1: "))
num2 = float(input("Enter number 2: "))
operations = input("""Enter the operation to be performed on the number:\n1. +\n2. - \n3. *\n4. / \n""") 
if operations == '+':
    print(num1+num2)
elif operations == '-':
    print(num1-num2)
elif operations == "*":
    print(num1*num2)
elif operations == "/":
    print(num1/num2)
else:
    print("Invalid operation")
    