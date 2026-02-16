"""
Assignment_M3_Raker_Bailey.py

This program is to operate as a basic gradebook. The program will begin by welcoming the user.
It will then prompt the user to enter a class that they would like to enter a grade for. It will
then prompt the user to enter a score between 1 - 100 for that class. It will prompt the user if 
they would like to enter another grade, which will loop back to the first two questions. Once the
user decides to not enter any more grades, it will ask the user if they would like to view the grade
summary report. If the user chooses to view the report, it will display the classes and grades in a 
formatted output. 

"""

score : int
letter : str
class_name : str


classes = []

keep_enter_grades = "y"
view_report = "y"

# Print a welcom message to the screen.
print("Welcome to the Grade Book!")
print("\n")

# While the user would like to enter grades into the gradebook, prompt the user to enter a class name and
# a grade associated with the class.
while keep_enter_grades.lower() == "y":
    class_name = input("Please enter the class that you would like to enter a grade for: ")

    # While the input is a vailid input of a number between 0 - 100, convert the grade into a letter 
    # and add it into the list
    while True:
        score = input("Please enter a numerical score to convert to a letter grade: ")
        # If the score is a digit, verify that the score is within range of 0 - 100
        if score.isdigit():
            score = int(score)

            if 0 <= score <= 100:
                break
            else:
                print("The number must be between 0 and 100.")
        else:
            print("Please enter a valid input! (0 - 100)")
    # If the score meets a condition, it will assign the letter, for example if the 
    # score is greater than 93 it will assign an A, if it below that of a 60 it will
    # be assigned an F. All other conditions will range bettwen A - F.
    if score >= 93:
        letter = "A"
    elif score >= 90:
        letter = "A-"
    elif score >= 86:
        letter = "B+"
    elif score >= 83:
        letter = "B"
    elif score >= 80:
        letter = "B-"
    elif score >= 76:
        letter = "C+"
    elif score >= 73:
        letter = "C"
    elif score >= 70:
        letter = "C-"
    elif score >= 66:
        letter = "D+"
    elif score >= 63:
        letter = "D"
    elif score >= 60:
        letter = "D-"
    else:
        letter = "F"


    classes.append([class_name, letter])

    # While the input to continue to enter grades is true, continue with entering
    # grades, otherwise, exit the gradebook.
    while True:
        keep_enter_grades = input("Would you like to enter another grade? (y/n)").lower()
        if keep_enter_grades == "y" :
            break
        elif keep_enter_grades == "n" : 
            print("\nNow leaving the grade book!")
            break
        print("Please enter a valid input! (y/n)")

# While the input is true to view the summary report, print the summary report,
# otherwise, exit the program.
while True:
    view_report= input("Would you like to view the full grade report? (y/n)").lower()
    if view_report == "y" :
        print("\nGrade Book Summary Report")
        print("-----------------------------")
        for class_name, letter in classes:
            print(f"{class_name:<15} {letter}")
        break

    elif view_report == "n" : 
        print("\nNow leaving the grade report summary!")
        break
    print("Please enter a valid input! (y/n)")





