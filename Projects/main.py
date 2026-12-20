try:
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))

    o = input("Enter the operation to be performed")


except Exception as e:
    print(f"Error: {e}")

finally :
    print(" the finally block is running")