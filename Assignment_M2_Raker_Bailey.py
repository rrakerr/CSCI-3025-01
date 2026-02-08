"""
Assignment_M2_Raker_Bailey.py

This program will prompt the user to input 3 numerical values. These values will then be used in
addition, subtraction, multiplication and division. It will then prompt the user to input a word
or phrase that will then be used to format differently. It will capitalize the first letter, then
the first letter of each word, and then every letter in the string. It will prompt the user to 
input a letter that is contained in the string which will then be used to locate, replace with the
letter "x" and then remove completely. The program will then prompt the user to enter two values to 
be compared, which will then set the boolean true or false if the values are equal.
"""

number1 : int
number2 : int
number3 : int
answer : int

string1 : str

scanLetter : chr

compare1 : int
compare2 : int

result : bool

# Prompt the user to enter 3 numbers to be used in a series of math equations.
print("Please enter 3 different numberical values to be used in a series of math equations:")
number1 = int(input("Please enter the first number: "))
number2 = int(input("Please enter the second number: "))
number3 = int(input("Please enter the third number: "))
print("The following calculations have been performed: ")

#Calculate the sum of the numbers from the input and print the answer
answer = number1 + number2 + number3
print("Addition: " + str(number1) + " + " + str(number2) + " + " + str(number3) + " = " + str(answer))
#Calculate the difference of the numbers from the input and print the answer
answer = number1 - number2 - number3
print("Subtraction: " + str(number1) + " - " + str(number2) + " - " + str(number3) + " = " + str(answer))
#Calculate the product of the numbers from the input and print the answer
answer = number1 * number2 * number3
print("Multiplication: " + str(number1) + " x " + str(number2) + " x " + str(number3) + " = " + str(answer))
#Calculate the quotient of the numbers from the input and print the answer to the screen
answer = number1 / number2 / number3
print("Division: " + str(number1) + " / " + str(number2) + " / " + str(number3) + " = " + str(answer))

string1 = input ("Please enter a word or phrase to be used for different string manipulations: ")

print("Your string with first letter capitalized: " + (string1.capitalize()))
print("Your string with first letter of each word capitalized: " + (string1.title()))
print("Your string with ALL letters capitalized: " + string1.upper())

scanLetter = input("Please enter a letter that is in the word or phrase entered: ")

print("The letter " + scanLetter + " is found at position: " + str(string1.find(scanLetter)))
print("Replacing the letter " + scanLetter + " with the letter x would look like: " + string1.replace(scanLetter,"x"))
print("Removing the letter " + scanLetter + "  would look like: " + string1.replace(scanLetter,""))

print("Now you will enter two number values that will be used for comparison: ")
compare1 = input("Please enter the number first value to be compared: ")
compare2 = input("Please enter the number second value to be compared: ")

#Compare if the values that have been input are equal to each other and set the boolean variable to true or false respecively
if compare1 == compare2:
    result = True
else:
    result = False

print("The value " + str(compare1) + " and " + str(compare2) + " are equal? " + str(result))



