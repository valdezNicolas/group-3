import math 
#math module has a command that makes finding factorials easier

def finding_factorial():
    number = input("What number would you like to find the factorial of?")
    #math.factorial is used to find factorial
    result = math.factorial(int(number))
    print(f"The factorial of {number} is: {result}")
    #Just a matter of using variables to create a legible and neat sentence

finding_factorial() 