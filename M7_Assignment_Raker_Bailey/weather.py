"""
weather.py

This module handles the tasks associated with the weather data for the Binghamoton,NY, area.
It will send a request to the Open-Meteo API called forecast, which takes in a location in 
latitude, longitude, timezone, and other optional parameters. It retrieves a JSON file containing
the weather data, and organizes the data into Python dictionaries and lists that the UI module
can utilize to display the data to the user.

"""

# Import the external library "requests" for the program to make API calls
import requests


# Constant to store the Open-Meteo forecast endpoint
URL = "https://api.open-meteo.com/v1/forecast"

# Location of Binghamton NY
LATITUDE = 42.0987
LONGITUDE = -75.9179
TIMEZONE = "America/New_York"


def get_weather():
    """
    Retrieves the weather data for Binghamton, NY from the Open-Meteo API
    
    Returns:
        dict: Parsed JSON weather data if the request is successful
        None: If there is a connection error
    
    """
    # Create a dictionary of parameters for the API request
    params = {
        
        "latitude" : LATITUDE,
        "longitude": LONGITUDE,
        "timezone" : TIMEZONE,

        # Use Fahrenheit instead of Celcius
        "temperature_unit" : "fahrenheit",

        # Use mph instead of kmh
        "wind_speed_unit" : "mph",

        # Request the current weather values
        "current": "temperature_2m,apparent_temperature,wind_speed_10m,weather_code",

        # Request the hourly weather vaulues
        "hourly": "temperature_2m,precipitation_probability,wind_speed_10m",

        # Request the daily weather values
        "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max"
    }

    try:
        # Send a get request to the API with a timeout of 10 seconds
        response = requests.get(URL, params=params,timeout = 10)

        # Raise an exception if the response is an error
        response.raise_for_status()

        # Convert the JSON into a python dictionary
        data = response.json()

        # Check if the JSON contains an error
        if "error" in data:
            raise ValueError(data.get("reason", "Unknown API error"))
        
        # Return the parsed weather data if there are no errors 
        return data

    # Handle network issues, timeouts, or bad responses
    except requests.exceptions.RequestException as e:
        print(f"\nConnection Error: {e}")
        return None
    
    # Handle API specific errors found in the JSON response
    except ValueError as e:
        print(f"\nAPI error: {e}")
        return None
    

def get_today_weather(data):
    """
    Extract today's current weather and the high and low temperatures

    Args:
        data (dict): The full weather data returned by the API

    Returns:
        dict: A dictionary containing selected weather for today
        None: If expected data is invalid or missing
    
    """

    try:
        # Access the current weather selection from the API response
        current = data["current"]

        # Access the daily weather selection from the API response
        daily = data["daily"]

        # Return a dictionary with only the values that are needed 
        return {
            # Current time
            "time" : current["time"],

            # Current Temperature
            "current_temp" : current["temperature_2m"],

            # Feels-like temperature
            "feels_like" : current["apparent_temperature"],

            # Current wind speed
            "wind_speed" : current["wind_speed_10m"],

            # Todays high temperature
            "high" : daily["temperature_2m_max"][0],

            # Todays low temperature
            "low" : daily["temperature_2m_min"][0]
        }
    
    # Return None if the JSON structure is missing expected data
    except(KeyError, IndexError, TypeError):
        return None


def get_weather_summary(data):
    """
    Extract a short summary of todays weather forecast

    Args:
        data (dict): The full weather data returned by the API

    Returns:
        dict: A dictionary containing today's date, high and low temperatures, and rain chance
        None: If expected data is invalid or missing
    
    """
    try:
        # Access the daily forecast section of the API response
        daily = data["daily"]

        # Return a small summary dictionary
        return {
            # Today's date
            "date" : daily["time"][0],

            # Today's high temperature
            "high" : daily["temperature_2m_max"][0],

            # Today's low temperature
            "low" : daily["temperature_2m_min"][0],

            # Today's chance of rain
            "rain_chance" : daily["precipitation_probability_max"][0]


        }
    
    # Return None if the expected fields are missing
    except(KeyError, IndexError, TypeError):
        return None
    
def get_hourly_weather(data, hours = 12):
    """
    Extract the hourly data as set from the forecast entries

    Args:
        data (dict): The full weather data returned by the API
        hours (int): The number of hourly entries to return, default 12

    Returns:
        list: A list of dictionaries containing hourly forecast data
        None: If the expected data is invalid or missing
    """

    try:
        # Access the hourly forecast section of the API response
        hourly = data["hourly"]

        # Slice the time for that many hours
        time = hourly["time"][:hours]

        # Slice the temperatures for that many hours
        temp = hourly["temperature_2m"][:hours]

        # Slice the precipitation probability for that many hours
        rain = hourly["precipitation_probability"][:hours]

        # Slice the wind speed for that many hours
        wind = hourly["wind_speed_10m"][:hours]

        # Create an empty list to store the hourly forecast
        hourly_list = []

        # For each hour in the forecast, add one dictionary 
        for i in range(len(time)):
            hourly_list.append({
                # Forecast time
                "time" : time[i],

                # Forecast temperature
                "temp" : temp[i],

                # Forecast rain probability
                "rain" : rain[i],

                # Forecast wind probability
                "wind" : wind[i]
            })
        # Return the complete list of hourly forecast dictionaries    
        return hourly_list
    
    # Return None if the expected data is not present
    except(KeyError, IndexError, TypeError):
        return None
    
def get_weekly_weather(data):
    """
    Extract a 7 day forcast from the daily weather
    
    Args:
        data (dict): The full weather data returned by the API

    Returns:
        list: A list of dictionaries containing daily forecast data
        None: If the expected data is invalid or missing
    
    """

    try:
        
        # Access the daily forecast section of API response
        daily = data["daily"]

        # Store each of the daily forecast values
        time = daily["time"]
        high = daily["temperature_2m_max"]
        low = daily["temperature_2m_min"]
        rain = daily["precipitation_probability_max"]

        # Create a list for the weekly forecast
        week_list = []

        # For each day in the forecast, add one dictionary
        for i in range(len(time)):
            week_list.append({
                # Date for the forecast day
                "time" : time[i],

                # High temperature for that day
                "high" : high[i],

                # Low temperature for that day
                "low" :  low[i],

                # Rain chance for that day
                "rain" : rain[i]
            })

        # Return the complete list of the weekly forecast    
        return week_list
    
    # Return None if the expected data is not present
    except(KeyError, IndexError, TypeError):
        return None

