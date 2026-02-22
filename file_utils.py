"""
file_utils

This module handles the file operations.
It can be used to save and load data to and from a text file.

Functions included:
- save(): Saves data to a file
- load(): Loads data from a file
- clear(): Clears data from a file


"""

def save(filename, data):
    """
    Saves a list of records to a file with the data being numbers seperated by a date time value

    Parameters:
        filename (str): The name of the file for the data to be stored
        data (list): A list of data in the format (number, timestamp)

    """
    # With the file being open as writable
    with open(filename, "w") as file:

        # For each value and time in the data list, write the value and time to the file
        for value, time in data:
            file.write(f"{value}, {time}\n")


def load(filename):
    """
    Loads a list of records to a file with the data being numbers seperated by a date time value

    Parameters:
        filename (str): The name of the file for the data to be loaded

    Return:
        data (list): The list of values and timestamps
    """

    # Initialize the list variable to store loaded data
    data = []

    # Try executing this code
    try:

        # With the file being open as readable
        with open(filename, "r") as file:
            # For each line in the file, strip the line and skip blank lines
            for line in file:
                line = line.strip()

                # If the line is blank, continue
                if line == "":
                    continue
                
                # Extract the number value and the time value separated on the comma
                value_str, time = line.split(",")

                # Assign the value extracted to a float value
                value = float(value_str)

                # Append the values that are extracted to the data list
                data.append((value, time))
    # Throw an exception if the file is not found without crashing the program            
    except FileNotFoundError:
        # Return an empty list of values
        return []
    
    # Return the loaded list of data from the file
    return data

def clear(filename):
    """
    Clears a file of all data.

    Parameters:
        filename (str): The name of the file for the data to be loaded

    """
    # With the file open and writable, immediatly close it clearing the file
    with open(filename, "w") as file:
        pass
