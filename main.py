"""
main.py

Main driver for the Virtual Pet Simulator.

This simulator is designed to prompt the user for their name first. Then it will prompt
the user to enter a menu option that correlates to a pet species that they would like to
raise in the simulator. They will then be prompted to give the pet a name. A UI will then
be output the the screen that will display a title of the simulator, a time clock, name of
the pet, an animation of the pet as ASCII art frames, stats for their hunger, energry, and happiness.
A feed is provided to give a status message to the user as well as options for actions such as
feeding, playing, resting and quitting the simulator. These menus will open sub menus for feeding
and playing that correlate to options specific to that species. This will then effect the stats
of this pet. The game will be over once the stats of the pet reach low enough for it to not be
sustainable to simualte a pet life. 



"""

# Import the function that runs the main game 
from game_logic import run_game


def main():
    """
    Starts the Virtual Pet Simulator.

    :Returns:
    None
    """
    run_game()

# Ensures that the file runs only when executed directly
if __name__== "__main__":
    main()