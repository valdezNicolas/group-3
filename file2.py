import math 
#math module has a command that makes finding factorials easier

number = input("What number would you like to find the factorial of?")
result = math.factorial(number)
print(f"The factorial of {number} is: {result}")