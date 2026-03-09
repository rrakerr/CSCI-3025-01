"""

simulator_utils.py

This module will contain helper functions to be used throughtout the pet simulator
program.

Functions:
- clamp(value, minimum, maximum)
- get_user_choice

"""

def clamp(value, minimum, maximum):
    """
    Uses a strategy known as a clamp to ensure the number that is passed through is within range

    Parameters:
        value (int) : number to be verified
        minimum (int) : minimum value of acceptable range
        maximum (int) : maximum value of acceptable range
    
    Return:
        minimum (int) : minimum value of the acceptable range if value < minimum
        maximum (int) : maximum value of the accptable range value > maximum
        value (int) : verified value that is within the acceptable range of minimum and maximum
    
    """

    # If the value is less than that of the minimum in the range, return the minimum of the range
    if value < minimum:
        return minimum
    
    # Else if the value is greater than the maximum in the range, return the maximum of the range
    elif value > maximum:
        return maximum
    
    # Value falls within the acceptable range of minimum and maximum, thus return the value
    return value

def get_user_choice(prompt, valid_choice):
    """
    Prompts the user until a valid choice is input.

    Parameters:
        prompt (str) : a message to prompt the user for their choice
        valid_choice (list) : list of valid numberical selections the user may input 

    Return
        user_choice (int) : the numerical choice entered from the user
    """
    # While the user needs to enter a valid input, prompt the user to input a valid choice
    while True:
        user_choice = input(prompt).strip()

        # If the user choice is whithin the list of valid choices, return the user choice
        if user_choice in valid_choice:
            return user_choice
        
        # Print a message to the user to try again if the choice is not within the valid list
        print("That is an invalid selection. Try again!")