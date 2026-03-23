"""
ui . py

This module will handle all of the user interface output for the Binghamton weather. It 
will display headers, menus and formatted weather data to the user.



"""



# Import the date time class for formatted date and time
from datetime import datetime


def print_header():
    """
    Prints the program header
    
    """
    # Print divider line
    print(("\n" + "-" * 60))

    # Print program title
    print("Binghamton Weather".center(60))

    # Print divider line
    print(("\n" + "-" * 60))

def print_menu():
    """
    Prints a menu with options
    
    """
    print("\nChoose an option: ")
    print("1) Today's Weather")
    print("2) Weather Summary")
    print("3) Hourly Forcast")
    print("4) Weekly Forcast")
    print("5) Exit")

def print_today_weather(today):
    """
    Prints the current weather information for today

    Args:
        today(dict): Dictionary containing today's weather data
    
    """
    # If data is missing, print a message
    if not today:
        print("\nWeather is UNAVAILABLE")
        return
    
    # Print weather values
    print(("\n" + "-" * 60))
    print("\nToday's Weather for Binghamton, NY".center(100))
    print(("\n" + "-" * 60))
    print(f"Time: {today["time"]}")
    print(f"Current Temperature: {today["current_temp"]}°F")
    print(f"Feels Like: {today["feels_like"]}°F")
    print(f"Wind Speed : {today["wind_speed"]} mph")
    print(f"High Today: {today["high"]}°F")
    print(f"Low Today: {today["low"]}°F")

def print_summary(summary):
    """
    Prints a summary of todays weather

    Args:
        summary(dict): Dictionary containing today's weather summary data
    
    
    """

    # If data is missing, print a message
    if not summary:
        print("\nSummary data is UNAVAILABLE")
        return
    
    # Print the summary values
    print(("\n" + "-" * 60))
    print("\nWeather Summary for Binghamton, NY".center(100))
    print(("\n" + "-" * 60))
    print(f"Date: {summary["date"]}")
    print(f"High: {summary["high"]}°F")
    print(f"Low: {summary["low"]}°F")
    print(f"Chance of Rain: {summary["rain_chance"]}%")

def print_hourly_weather(hourly_list):
    """
    Print the hourly weather values

    Args:
        hourly_list (list): List of dictionaries containing hourly weather data 
    
    
    
    """

    # IF data is missing, print a message
    if not hourly_list:
        print("\nHourly data is UNAVAILABLE")
        return
    
    # Print a section header
    print(("\n" + "-" * 100))
    print("Hourly Forcast for Binghamton, NY".center(100))
    print(("\n" + "-" * 100))

    # Loop through each of the entries 
    for hour in hourly_list:

        # Convert ISO time string into a datetime object
        date = datetime.fromisoformat(hour["time"])

        # Format the time into readible 12 hour format
        formatted_time = date.strftime("%I:%M %p").lstrip("0")

        # Print the formatted hourly data with columns
        print(
            f"{formatted_time:<10} | "
            f"Temp: {hour["temp"]:>5}°F | "
            f"Rain: {hour["rain"]:>3}% | "
            f"Wind: {hour["wind"]:>5} mph"  
        )

def print_weekly_weather(week_list):
    """
    Prints the 7-Day weather forecast

    Args:
        week_list (list): List of dictionaries containing daily weather data
    
    """
    # If data is missing, print a message
    if not week_list:
        print("\nWeekly data is UNAVAILABLE")
        return
    
    # Print a section header
    print(("\n" + "-" * 100))
    print("7 Day Forcast for Binghamton, NY".center(100))
    print(("\n" + "-" * 100))

    # For each day in the week, print the weather values
    for day in week_list:
        print(
            f"{day["time"]} | "
            f"High: {day["high"]}°F | "
            f"Low: {day["low"]}°F | "
            f"Rain: {day["rain"]}%"
        )