"""
Assignment_M1.py

This program will display a message to the user that my name is Bailey and I am learning 
Python. It will then prompt the user for a number that will be used in an addition and
multiplication calculation. The user will then be prompted for a second number to be used
in the calculation. The results of the calculation will be output to the user.
"""

print("Hello my name is Bailey and I am learning Python")

number1 = int(input("Enter a number to be added and multiplied: "))
number2 = int(input("Enter a number to be added and multiplide by the first number: "))

print("The sum of the two numbers is " + str(number1 + number2))
print("The product of the two numbers is " + str(number1 * number2))
