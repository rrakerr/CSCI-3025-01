"""
main.py

This is the main program for the expense tracker. 

This program will utilize:
calculation_utils.py to calcualte the sum and average.
file_utils to save, load and clear the expense data.
datetime built in module to show when expenses are added.



"""
# Import the built in module for date and time
import datetime

# Import a custom module for the file operations
import file_utils

# Import custom calculation functions from the custom calculations module
from calculation_utils import sum, average

# Define a constant global variable to be used for the file name
DATA_FILE = "data.txt"


def menu():
    """
    Outputs a main menu to the user
    
    """
    print("\n ---------- My Expense Tracker -----------")
    print("1) Add an expense")
    print("2) Show all expenses")
    print("3) Show sum and average")
    print("4) Save expenses")
    print("5) Load expenses")
    print("6) Remove all expenses")
    print("7) Exit")

def get_value(prompt):
    """
    Prompts the user for an input value. Verifies that the 
    value entered is valid and the number is 0 or greater

    Returns:
        value (float): value input from the user
    
    """

    # While true, promt the user for a valid input
    while True:
        value = input(prompt)

        # Try to execute this code
        try:

            # Cast the value to a float value
            value = float(value)

            # If the value is less than 0, prompt the user to enter a valid number
            if value < 0:
                print("Enter a number 0 or higher!")
                continue
            
            # Retrun the verified value
            return value

        # Catch the error if the conversion to a float fails
        except ValueError:
            print("Enter a valid NUMBER!")

def main():
    """
    The main driver function for the expense tracker program. Handles
    the menu interaction and program logic using functions from other 
    modules for calculations and file operations.
    
    """

    # Initialze an empty list to store the expenses with each element being stored
    # as (value, timestamp)
    expenses = []

    # While true, execute the main program until the user chooses to exit
    while True:

        # Output the menu to the user
        menu()

        # Prompt the user to enter a menu option 1 - 7
        menu_selection = input("Choose an option (1-7): ")

        # If the menu selection is 1, add an expense to the list
        if menu_selection == "1":

            # Prompt the user to enter an expense amount that will be the cost
            cost = get_value("Enter the expense amount: ")

            # Get the current time in the format of YYYY-MM-DD HH:MM:SS
            now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Add the data to the list that contains the cost input from the user and the date time
            expenses.append((cost, now))

            # Print a message to the user that an expense was added to the list at the current time
            print("Expense added at:" , now)

        # Else if the menu selection is 2, show the current list of expenses
        elif menu_selection == "2":

            # If there are data in the list, print a message to the screen that there is nothing there
            if len(expenses) == 0:
                print("There are no expenses recoreded....")
            # Else, the list must have expenses    
            else:
                # Print a header to the screen
                print("\nYour expenses:")

                # Print a divider to the screen
                print("-" * 70)
                
                # For each of the elements in the list starting with 1, print a formatted output to the
                # screen with the expense and the time the expense was added
                for i , (amount, timestamp) in enumerate (expenses, start = 1):
                    print(f"{i + 1:<3}) ${amount:>15,.2f}   |   Added on: {timestamp}")

                # Print a divider to the screen
                print("-" * 70)

        # Else if the menu selection is 3, show the sum and average of the values within the list
        elif menu_selection == "3":

            # Initiialize a list to hold only the numerical values that represent expenses
            value_only = []

            # For the elements in the expenses list, assign only the numberical value to the new 
            # list
            for expense in expenses:
                value = expense[0]
                value_only.append(value)

            # Calculate the sum of all the values in the list of expenses
            total = sum(value_only)

            # Calcualte the average of all the values in the list of expenses
            avg = average(value_only)

            # Print a header with the total and average values to the screen
            print("\n ---------- Summary Report ----------")
            print(f"Total:  {total:.2f}")
            print(f"Average:  {avg:.2f}")
        
        # Else if the menu selection if 4, save the expenses to a file
        elif menu_selection == "4":
            
            # Save the data to the file
            file_utils.save(DATA_FILE, expenses)

            # Print a message to the user to indicate how many entries were saved and to which file
            print(f"Saved {len(expenses)} expense(s) to {DATA_FILE}")
        
        # Else if the menu selection if 5, load the expenses from the file
        elif menu_selection == "5":
            
            # Assign the expenses loaded from the file to the list of expenses
            expenses = file_utils.load(DATA_FILE)

            # Print a message to the user indicating how many entries were loaded and from which file
            print(f"Loaded {len(expenses)} expense(s) from {DATA_FILE}")

        # Else if menu selection is 6, clear the file of all contents
        elif menu_selection == "6":

            # Prompt the user to confirm that they would like the file to be cleared
            confirm = input("Are you sure you would like to remove all expenses? (y/n)").lower()

            # If the user enters y (yes), the file will read in all of the expenses and clear the file
            if confirm == "y":
                expenses = file_utils.load(DATA_FILE)

                file_utils.clear(DATA_FILE)

                # Print a message to the user to indicate how many entries of the file were removed
                print(f"{len(expenses)} expense(s) were successfully removed...")
                
                # Reinitialize the list of expenses to be empty
                expenses = []
            # Else if not y (yes), the tile will not be cleared
            else:

                # Print a message to the user that the file was not cleared
                print("The file will not be cleared...")

        # Else if the menu selection is 7, exit the program
        elif menu_selection == "7":

            # Print an exit message to the screen
            print("Now leaving the expense tracker...")
            break
        
        # Else the input must be invalid
        else:
            print("Invalid choice!!! Choose a number 1 - 7! ")

# Ensures that the program will only run if executed directly
if __name__=="__main__":
    main()