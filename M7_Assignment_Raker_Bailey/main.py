"""
main.py

This module is the main driver of the program that will display Binghamton,NY weather forecast. It
connects the weather logic module and the user interface module, displays a menu and responds to
the users choice.

"""



# Import the weather data functions from the weather module
from weather import (
    get_weather,
    get_today_weather,
    get_hourly_weather,
    get_weather_summary,
    get_weekly_weather
)

# Import the print and menu functions from the ui module
from ui import (
    print_header,
    print_menu,
    print_today_weather,
    print_summary,
    print_hourly_weather,
    print_weekly_weather
)

def main():
    """
    Run the Binghmaton weather program

    This function will display the program header, retrieves the weather data,
    prints a menu, and handles the user menu choice until the user chooses to
    exit.
    
    
    
    """

    # Print the header
    print_header()

    # Retrieve the weather data from the API
    data = get_weather()

    # If the API request fails, print a message
    if data is None:
        print("There is no data available to use... troubleshoot??")
        return
    
    # While the program is running, display a menu
    while True:

        # Print the menu
        print_menu()

        # Prompt the user to input a menu choice
        user_choice = input("Enter a choice: ").strip()

        # Print today's weather
        if user_choice == "1": 
            today = get_today_weather(data)
            print_today_weather(today)
        
        # Print a weather summary
        elif user_choice == "2":
            summary = get_weather_summary(data)
            print_summary(summary)
        
        # Print the hourly forecast
        elif user_choice == "3":
            hourly = get_hourly_weather(data)
            print_hourly_weather(hourly)
        
        # Print the weekly forecast
        elif user_choice == "4":
            weekly = get_weekly_weather(data)
            print_weekly_weather(weekly)

        # Exit the program
        elif user_choice == "5":
            print("\nNow Exiting......")
            break

        # If anything is input that is not a menu selection, print a message
        else:
            print("\nInvalid choice, please enter a menu option...")

# run the program only if this file is executed directly
if __name__ == "__main__":
    main()