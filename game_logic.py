"""
game_logic.py

Main game loop and menu logic for the Virtual Pet Simulator.
"""

# Import the user choice helper for a valid menu input
from simulator_utils import get_user_choice

# Import the User class for the player states
from user import User

# Import the pet classes
from pets import Cat,Dog,Horse,Fish,Owl,Turtle

# Import the UI functions used for the simulator
from UI import init_ui, update_ui, shutdown_ui, get_menu_command, get_food_choice, get_play_choice,log_message


def choose_pet():
    """
    Lets the player choose which pet they want and returns that pet object.

    :Returns:
    Pet: A Pet object (Cat, Dog, Horse, Fish, Owl, or Turtle)
    """

    # Print a menu to the screen
    print("\n Choose the pet that you would like to raise:")
    print("1) Cat")
    print("2) Dog")
    print("3) Horse")
    print("4) Fish")
    print("5) Owl")
    print("6) Turtle")

    # Get the user choice of pet 
    pet_choice = get_user_choice("Enter an option 1 - 6: ", ["1","2","3","4","5","6"])

    # Prompt the user for a name for their pet
    name = input("Enter a name for your pet: ").strip()

    # Default the name if blank
    if name == "":
        name = "Big Dog"
    
    # Determine the user choice and return that pet
    if pet_choice == "1":
        return Cat(name)
    if pet_choice == "2":
        return Dog(name)
    if pet_choice == "3":
        return Horse(name)
    if pet_choice == "4":
        return Fish(name)
    if pet_choice == "5":
        return Owl(name)
    if pet_choice == "6":
        return Turtle(name)
def run_game():
    """
    Runs the main game

    :Returns:
    None
    """

    # Print a basic title to the screen
    print("Pet Simulator")

    # Prompt the user to enter their name
    user_name = input("Please enter your name: ").strip()

    # Default the name if blank
    if user_name == "":
        user_name = "User"

    # Prompt the user to choose their pet
    pet = choose_pet()

    # Create a user object with the chosen pet
    user = User(user_name, pet)

    # Initialize the User Interface
    init_ui(user)

    # Show the starting message
    log_message(f"{user.user_name} is caring for {pet.name} the {pet.species}")

    # Increment the counter for the blink timing
    frame_index = 1

    # Run until quit
    while True:

        # Refresh the UI 
        update_ui(user,frame_index)

        #Increase frame counter
        frame_index += 1

        # Get user menu choice
        user_choice,frame_index = get_menu_command(user, frame_index)

        # If choice is 1 Feed the pet and display a message
        if user_choice == "1":
            food_key = get_food_choice(pet)
            if food_key is None:
                log_message("Feeding Cancelled.")
                continue

            message = user.feed(food_key)
            if message is None:
                message = F"{pet.name} was fed"
            log_message(message)

            pet.pass_the_time()

        # Else if the choice is 2, play with the pet and display a message
        elif user_choice == "2":
            play_key = get_play_choice(pet)
            if play_key is None:
                log_message("Playing Cancelled.")
                continue

            message = user.play(play_key)
            if message is None:
                message = F"You played with {pet.name}"
            log_message(message)

            pet.pass_the_time()

        # Else if the choice is 3, let the pet rest and display a message
        elif user_choice == "3":
            message = user.rest()
            if message is None:
                message = f"{pet.name} took a rest."
            pet.pass_the_time()

        # Else if the choice is 4, quit the program
        elif user_choice == "4":
            log_message("Goodbye!")
            shutdown_ui()
            break



            