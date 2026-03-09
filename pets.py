"""

pets.py

This module contains the pet classes for the pet simulator. Each subclass will contain a 
species name as well as the food and play choices for that pet. To demonstrate inheritance
behavior, I have changed the way time moves for the Fish by overriding the pass the time function.
Each pet will have stats associated to their hunger, energy, and happiness which will determine their
mood. This will reflect in a message and a change in the UI.

"""

#Import helper functions that are used to keep the stats in range
from simulator_utils import clamp

class Pet:
    """
    Base pet class

    This class stores pet state (name, hunger, energy, happiness) and defines
    shared behavior (eat, play, sleep, time passing, mood checks).

    :Attributes:
    name (str): Pet name
    species (str): Species label
    """

    # Default label for the species in the base class
    species = "Pet"

    # Food options for the species
    FOOD = {}

    # Play options for the spcies
    PLAY = {}

    def __init__(self, name, hunger = 50, energy = 50, happiness = 50):
        """
        Constructs a Pet object

        :Parameters:
        name (str): Pet name
        hunger (int): Starting hunger value
        energy (int): Starting energy value
        happiness (int): Starting happiness value

        :Returns:
        None
        """

        # Store the pet name
        self.name = name

        # Store hunger stat
        self._hunger = 50

        # Store energy stat
        self._energy = 50

        # Store happiness stat
        self._happiness = 50

        # Set hunger using the property setter
        self.hunger = hunger

        # Set energy using the property setter
        self.energy = energy

        # Set happiness using the property setter
        self.happiness = happiness

    def __str__(self):
        """
        Returns a user-friendly string for the pet

        :Returns:
        str: Friendly description of the pet
        """

        return f"{self.name} the {self.species} (H:{self.hunger} E:{self.energy} P:{self.happiness})"
    
    @property
    def hunger(self):
        """
        Gets hunger value

        :Returns:
        int: Current hunger
        """
        return self._hunger
    
    @hunger.setter
    def hunger(self, value):
        """
        Sets hunger value (clamped 0-100).

        :Parameters:
        value (int): New hunger value

        :Returns:
        None
        """

        # Clamp and store the value
        self._hunger = clamp(int(value), 0 , 100)

    @property
    def energy(self):
        """
        Gets energy value.

        :Returns:
        int: Current energy
        """

        # Return the energy value
        return self._energy
    
    @energy.setter
    def energy(self,value):
        """
        Sets energy value (clamped 0-100).

        :Parameters:
        value (int): New energy value

        :Returns:
        None
        """

        # Clamp and store the value
        self._energy = clamp(int(value), 0 , 100)

    @property
    def happiness(self):
        """
        Gets happiness value.

        :Returns:
        int: Current happiness
        """

        # Return the happiness value
        return self._happiness

    @happiness.setter
    def happiness(self, value):
        """
        Sets happiness value (clamped 0-100).

        :Parameters:
        value (int): New happiness value

        :Returns:
        None
        """

        # Clamp and store value        
        self._happiness = clamp(int(value), 0 , 100)

    def apply_stat_changes(self, effects):
        """
        Applies a dictionary of stat changes to the pet.

        :Parameters:
        effects (dict): Dictionary like {"hunger": -10, "energy": 5, "happiness": 2}

        :Returns:
        None
        """

        # Update hunger stat
        self.hunger = self.hunger + effects.get("hunger", 0)

        # Update energy stat
        self.energy = self.energy + effects.get("energy", 0)

        # Update happiness stat
        self.happiness = self.happiness + effects.get("happiness", 0)

    def eat(self, food_key):
        """
        Feeds the pet using a key from the FOOD dictionary.

        :Parameters:
        food_key (str): Food selection key (example: "1")

        :Returns:
        str: Message describing the result
        """

        # Unpack the food key
        food_name, effects, message = self.FOOD[food_key]

        # Apply changes to the stats
        self.apply_stat_changes(effects)

        # Return a message
        return f"{self.name} the {self.species} eats {food_name}. {message}"

    def play(self, play_key):
        """
        Plays with the pet using a key from the PLAY dictionary.

        :Parameters:
        play_key (str): Play selection key (example: "1")

        :Returns:
        str: Message describing the result
        """        

        # Unpack the play key
        play_name, effects, message = self.PLAY[play_key]

        # If play is too low, display a message and prevent play
        if self.energy <= 10:
            return f"{self.name} is too tired to play. Try letting them get rest for a bit..."
            
        # Apply changes to stats
        self.apply_stat_changes(effects)

        # Return a message
        return f"You {play_name} with {self.name}. {message}"

    def sleep(self):
        """
        Lets the pet rest (energy up, hunger up).

        :Returns:
        str: Message describing the result
        """

        # Increase energy stat
        self.energy = self.energy + 25

        # Increase hunger stat
        self.hunger = self.hunger + 10

        # Return a message
        return f"{self.name} slept soundly..."

    def pass_the_time(self):
        """
        Applies natural stat drift when time passes.

        :Returns:
        None
        """

        # Increase hunger stat
        self.hunger = self.hunger + 3

        # Decrease energry stat
        self.energy = self.energy - 2

        # Decrease happiness stat
        self.happiness = self.happiness - 2

    def mood_status(self):
        """
        Returns a text description of the pet's mood

        :Returns:
        str: Mood message
        """

        if self.hunger >= 80:
            return "looks VERY HUNGRY!"
        if self.energy <= 15:
            return "looks EXHAUSTED..."
        if self.happiness <= 20:
            return "looks sad....."
        if self.happiness >=90 and self.energy >= 60 and self.hunger <= 20:
            return "looks AMAZING!!!!!"
        
        return "seems to be doing alright."
    
    def needs_assistance(self):
        """
        Returns True if the pet is in a warning state.

        :Returns:
        bool: True if pet needs attention
        """

        return self.hunger >= 80 or self.energy <= 15 or self.happiness <= 20
    
    def game_over(self):
        """
        Returns True if the pet has reached a losing condition.

        :Returns:
        bool: True if game over
        """

        return self.hunger >= 100 or self.happiness <= 0
    
    def game_over_message(self):
        """
        Returns a message explaining the losing condition.

        :Returns:
        str: Game over message
        """
        if self.hunger >= 100:
            return f"{self.name} starved...."
        if self.happiness <= 0:
            return f"{self.name} lost the will to live..."
        
        return "GAME OVER"
        
class Cat(Pet):
    """
    Cat subclass.

    Inherits from Pet and overrides FOOD and PLAY choices.
    """
    species = "Cat"
    FOOD = {
        "1": ("Tuna", {"hunger": -29, "happiness": 6}, "Purr... Purr... PURRRR!"),
        "2": ("Dry Kibble", {"hunger": -10, "happiness": 1}, "...meow...(thanks)"),
        "3": ("Treat", {"hunger": -5, "happiness": 10}, "(Finally the good stuff!)")        
    }
    PLAY ={
        "1": ("Cardboard Box", {"energy": -4,"hunger" : 4, "happiness": 10}, "(Now this is my castle, you are my subjects...)"),
        "2": ("Lazer Show", {"energy": -14,"hunger" : 10, "happiness": 15}, "(There I got it!!.... where did it go?.... AHA)"),
        "3": ("String", {"energy": -10,"hunger" : 6, "happiness": 12}, "(A SNAKE!!! ILL SAVE YOU!!!)")

    } 

class Dog(Pet):
    """
    Dog subclass.

    Inherits from Pet and overrides FOOD and PLAY choices.
    """
    species = "Dog"
    FOOD = {
    "1": ("Steak", {"hunger": -29, "happiness": 6}, "ruff! ruff! (this is too good!)"),
    "2": ("Dog Chow", {"hunger": -10, "happiness": 1}, "....bark (same ol' chow)"),
    "3": ("Peanut Butter", {"hunger": -5, "happiness": 10}, "(Finally the good stuff!)")        
    }
    PLAY ={
        "1": ("Rope Toy", {"energy": -4,"hunger" : 4, "happiness": 10}, "Grrrr....(NO THIS IS MINE!!!)"),
        "2": ("Fetch", {"energy": -14,"hunger" : 10, "happiness": 15}, "(Ill get it!!)"),
        "3": ("Walk around the block", {"energy": -10,"hunger" : 6, "happiness": 12}, "(Adventure!!)")
    }

class Horse(Pet):
    """
    Horse subclass.

    Inherits from Pet and overrides FOOD and PLAY choices.
    """
    species = "Horse"
    FOOD = {
    "1": ("Carrot", {"hunger": -29, "happiness": 6}, "CRUNCH! (mmm my favorite!))"),
    "2": ("Hay", {"hunger": -10, "happiness": 1}, ".... (they say it's just for me...)"),
    "3": ("Apple", {"hunger": -5, "happiness": 10}, "CRUNCH CRUNCH (Finally something sweet!)")        
    }
    PLAY ={
        "1": ("Grooming", {"energy": -4,"hunger" : 4, "happiness": 10}, "....(Now thats the spot!)"),
        "2": ("Laps", {"energy": -14,"hunger" : 10, "happiness": 15}, "....(I could run forever!)"),
        "3": ("Jumping", {"energy": -10,"hunger" : 6, "happiness": 12}, "....(I can get over anything!!)")
    }

class Fish(Pet):
    """
    Fish subclass.

    Inherits from Pet and overrides FOOD and PLAY choices.
    Also overrides pass_the_time to demonstrate inheritance behavior change.
    """
    species = "Fish"
    FOOD = {
    "1": ("Shrimp", {"hunger": -29, "happiness": 6}, ".... (mmm my favorite!))"),
    "2": ("Flakes", {"hunger": -10, "happiness": 1}, ".... (ohh how original...)"),
    "3": ("Algea Wafer", {"hunger": -5, "happiness": 10}, "CRUNCH (this is goood!)")        
    }
    PLAY ={
        "1": ("Explore tank", {"energy": -4,"hunger" : 4, "happiness": 10}, "....(Whats over there?)"),
        "2": ("Laps", {"energy": -14,"hunger" : 10, "happiness": 15}, "....(I could swim forever!)"),
        "3": ("Bubble Chase", {"energy": -10,"hunger" : 6, "happiness": 12}, "....(Ill pop all the bubbles!)")
    }
    def pass_the_time(self):
        """
        Applies natural stat drift for Fish.

        Fish lose energy a little slower than other pets.

        :Returns:
        None
        """

        self.hunger = self.hunger + 3 
        self.energy = self.energy - 1  
        self.happiness = self.happiness - 2 

class Owl(Pet):
    """
    Owl subclass.

    Inherits from Pet and overrides FOOD and PLAY choices.
    """
    species = "Owl"
    FOOD = {
    "1": ("Pellets", {"hunger": -29, "happiness": 6}, "CRUNCH! (mmm my favorite!))"),
    "2": ("Lettuce", {"hunger": -10, "happiness": 1}, "Hoot! (a classic...)"),
    "3": ("Berries", {"hunger": -5, "happiness": 10}, "HOOT! HOOT! (Finally something sweet!)")        
    }
    PLAY ={
        "1": ("Head Tilt", {"energy": -4,"hunger" : 4, "happiness": 10}, "Hoot...(I can see you upside down!)"),
        "2": ("Perch", {"energy": 14,"hunger" : 10, "happiness": 15}, "....(This is the best day ever!)"),
        "3": ("Spread Wings", {"energy": -10,"hunger" : 6, "happiness": 12}, "HOOT HOOT HOOT (I can fly over anything!!)")
    }

class Turtle(Pet):
    """
    Turtle subclass.

    Inherits from Pet and overrides FOOD and PLAY choices.
    """
    species = "Turtle"
    FOOD = {
    "1": ("Pellets", {"hunger": -29, "happiness": 6}, "CRUNCH! (mmm my favorite!))"),
    "2": ("Lettuce", {"hunger": -10, "happiness": 1}, "...... (a classic...)"),
    "3": ("Berries", {"hunger": -5, "happiness": 10}, "..... (Finally something sweet!)")        
    }
    PLAY ={
        "1": ("Slow Walk", {"energy": -4,"hunger" : 4, "happiness": 10}, "....(Ill get there one day!)"),
        "2": ("Shell Hide", {"energy": -14,"hunger" : 10, "happiness": 15}, "....(This is my safe space....)"),
        "3": ("Sun Bathing", {"energy": 10,"hunger" : 6, "happiness": 12}, "....(This is such a fine day!!)")
    }



