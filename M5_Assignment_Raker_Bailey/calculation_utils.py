"""
calculation_utils

This module contains functions that will help in calculation. 
This can be used to compute the sum and averages of numbers.
"""

def sum(numbers):
    """
    Returns the sum of a list of numbers.
    
    Parameters:
         numbers (list): List of numeric values.

    Return:
         sum (float): Sum of the numbers or 0 if empty.
    """

    # If the length of the numbers list is 0, return 0
    if len(numbers) == 0:
        return 0
    
    # Initialize the sum variable
    sum = 0

    # For each element in the list of numbers, add the sum to the existing sum
    for n in numbers:
        sum = sum + n

    # Return the sum of the numbers in the list
    return sum


def average(numbers):
    """
    Returns the average of a list of numbers.
    
    Parameters:
      numbers (list): List of numberic values.

    Return:
      average (float): Average value or 0 if empty.
    """

    # If the length of the numbers list is 0, return 0
    if len(numbers) == 0:
        return 0
    
    # Return the sum of the numbers divided by the length of the numbers
    # as the average calculated
    return sum(numbers) / len(numbers)