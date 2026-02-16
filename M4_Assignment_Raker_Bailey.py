"""
Assignment_M4_Raker_Bailey.py

This program will generate a random password at the user specified length. The program will prompt
the user to enter the number to represent the length of the password that they wish to create. The 
program will then prompt the user if they would like this password to contain special characters. 
It will then output a random string to represent the random password. It will tell the user the 
strength of their password based on its length. 

The functions used in this program:

verify_password_length
generate_password
password_strength
scope


"""

import string
import random


#Global variable
PROGRAM_NAME = "Password Generator"



def verify_password_length(length):
    """
    Verify that the password meets the minimum length requirement of 6.

    
    :param length: The desired length of the password.

    :return length: The validated password length.

    :raises ValueError: If the length is less than 6.
    """
    #If the length is less than 6, raise the value error and output a message.
    if length < 6:
        raise ValueError("Password length must have at least 6 values.")
    return length


def generate_password(length, include_special_character = True):
    """
    Generates a random password string using letters, numbers, and symbols (if selected).

    
    :param length: The desired length of the password.
    include_special_characters: Optional choice on to include symbols into the password.

    :return password: A randomly generated password string.

    """
    # Combine all of the uppercawwe and lowercase letters with digits
    characters = string.ascii_letters + string.digits

    # If the user chooses to have symbols in their password string, add all punctionation
    # characters to the possible usable characters in the password
    if include_special_character:
        characters += string.punctuation

    # Generate a password by randomly choosing the number of characters. The join
    # function combines the list of randomly chosen characters into a single string
    password = "".join(random.choice(characters)for _ in range(length))

    # Return the generated password.
    return password

def password_strength(password):
    """
    Determines the strength of the generated password based on the length.
    
    :param password: the randomly generated password string.

    :return a string message that is associated to the password strength.

    """
    # If the password length is less than 8, it is weak
    if len(password) < 8:
        return "weak!"
    # Else if the password length is between 8 and 12, it is moderate
    elif len(password) < 12:
        return "moderate..."
    # Else the password is strong.
    else:
        return "STRONG!!"
    
def scope():
    """
    Demonstrates the use of local and global variables.

    Prints a local variable and accesses the global variable to
    illustrate the scope rules.

    """
    # Local variable that will only be used in the function
    local_message = "This variable is only able to be used within this function."

    # Print the message, which works due to being inside of the function
    print(local_message)

    # Print the global varialbe, which works due to it being accessable inside functions
    print("The global variable:", PROGRAM_NAME)

def main():

    # Print the name of the program using the global variable
    print(f"Welcome to the {PROGRAM_NAME}")

    # Try and execute code that may cause an error
    try:
        
        # Prompt the user to input a desired password length
        while True:
            try:
                input_length = int(input("Please enter the length of the password you would like to generate: "))

                # Verify the password length meets the requirements
                length = verify_password_length(input_length)
                break
            except ValueError as ve:
                print("Input Error!", ve)
            except Exception as e:
                print("Unexpected Error: " , e)
        while True:
            try:
                # Prompt the user if they would like their password to include special characters
                special_character_choice = input("Would you like to include special characters? (y/n): ")
                break
                # If the user enters a choice that is not a y or a n, it is invalid and raise the ValueError
                if special_character_choice not in ["y", "n" ]:
                    raise ValueError("Invalid choice!! Choose y or n")
            except ValueError as ve:
                print("Input Error! ", ve)
        
        # Convert the string that has been input into a boolean value
        include_special_character = True if special_character_choice == "y"else False

        # Generate the pasword using the verified length and the users choice for special characters
        password = generate_password(length, include_special_character)

        # Determine the strength of the password
        strength = password_strength(password)

        # Print the generated password string
        print("\nYour generated password: ", password)

        # Print the determined password strength
        print("Your password strength: ", strength)

    # Except the first possible error, if any ValueError has been raised print the message
    except ValueError as ve:
        print("Input Error: ", ve)
    
    # Handle any other unexpected errors 
    except Exception as e:
        print("Unexpected Error, " , e)

    print("\nA variable scope example: ")

    # Calls the function to demonstrate scope, printing a local variable inside the function as
    # well as the global variable.
    scope()

    # Try and print the local variable outide of the function
    try:
        print(local_message)

    # Catch the specific error that occurs when a variable is not defined, in this case there is 
    # no definition of the variable since it is only defined in the function it is in.     
    except NameError:
        print("Error: the local message is not accessable outside of the function!!!!")

if __name__ == "__main__":
    main()