"""
user.py

Defines the User class for the Virtual Pet Simulator.
"""

class User:
    """
    Represents the player in the simulator.

    A User owns a pet and performs actions such as feeding,
    playing, and resting the pet.

    :Attributes:
    user_name (str): Name of the player
    pet: Pet object owned by the player
    """

    def __init__(self, user_name, pet):
        """
        Constructs a User object.

        :Parameters:
        user_name (str): Name of the player
        pet: Pet object assigned to the player

        :Returns:
        None
        """

        # Store the player name
        self.user_name = user_name

        # Store the pet object
        self.pet = pet

    def feed(self, food_key):
        """
        Feeds the user's pet.

        :Parameters:
        food_key (str): Key used to select a food option

        :Returns:
        str: Message returned from the pet's eat method
        """

        # Feed the pet
        return self.pet.eat(food_key)

    def play(self, play_key):
        """
        Plays with the user's pet.

        :Parameters:
        play_key (str): Key used to select a play option

        :Returns:
        str: Message returned from the pet's play method
        """

        # Play with the pet
        return self.pet.play(play_key)

    def rest(self):
        """
        Allows the user's pet to rest.

        :Returns:
        str: Message returned from the pet's sleep method
        """

        # Let the pet rest
        return self.pet.sleep()

    def __str__(self):
        """
        Returns a user-friendly string representation.

        :Returns:
        str: Description of the user and their pet
        """

        return f"{self.user_name} is caring for {self.pet.name} the {self.pet.species}."