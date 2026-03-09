"""
animal_frames.py

Stores all ASCII art frames for each animal species.

Each animal uses the same mood keys:
- "awake"
- "happy"
- "unhappy"
- "blink"
- "sleeping"


This art was sourced from https://www.asciiart.eu/
"""

# Cat Frames
CAT_FRAMES = {
    "awake": r"""
      /\_/\  (
     ( o.o ) _)
       \" /  (
     ( | | )
    (__d b__)
""",
    "happy": r"""
      /\_/\  (   ♥
     ( ^.^ ) _)  ♥
       \" /  (   ♥
     ( | | )
    (__d b__)
""",
    "unhappy": r"""
      /\_/\  (   ☁
     ( T.T ) _)  ☂
       \" /  (   .
     ( | | )
    (__d b__)
""",
    "blink": r"""
      /\_/\  (
     ( -.- ) _)
       \" /  (
     ( | | )
    (__d b__)
""",
    "sleeping": r"""
      /\_/\  (  zZz
     ( -.- ) _)  zZz
       \" /  (
     ( | | )
    (__d b__)
"""
}

# Dog Frames
DOG_FRAMES = {
    "awake": r"""
       /^-^\
      / O O \
     /   Y   \
     V \ v / V
       / - \
      /    |
(    /     |
 ===/___) ||
""",
    "happy": r"""
       /^-^\      ♥
      / ^ ^ \     ♥
     /   Y   \    ♥
     V \ v / V
       / - \
      /    |
(    /     |
 ===/___) ||
""",
    "unhappy": r"""
       /^-^\      ☁
      / T T \     ☂
     /   Y   \    .
     V \ v / V
       / - \
      /    |
(    /     |
 ===/___) ||
""",
    "blink": r"""
       /^-^\
      / - - \
     /   Y   \
     V \ v / V
       / - \
      /    |
(    /     |
 ===/___) ||
""",
    "sleeping": r"""
       /^-^\
      / o o \
     /   Y   \   zZz
     V \ v / V    zZz
       / - \
      /    |
(    /     |
 ===/___) ||
"""
}

# Horse Frames
HORSE_FRAMES = {
    "awake": r"""
               ,--,
         _ ___/ /\|
     ,;'( )__, )  ~
    //  //   '--;
    '   \     | ^
         ^    ^
""",
    "happy": r"""
               ,--,   ♥
         _ ___/ /\|  ♥
     ,;'( )__, )  ~  ♥
    //  //   '--;
    '   \     | ^
         ^    ^
""",
    "unhappy": r"""
               ,--,   ☁
         _ ___/ /\|  ☂
     ,;'( )__, )  ~  .
    //  //   '--;
    '   \     | ^
         ^    ^
""",
    "blink": r"""
              ,--,
        _ ___/ /\|
    ,;'( )__, )  ~
   //  //   '--;
   '   \     | ^
        ^    ^
""",
    "sleeping": r"""
               ,--,  zZz
         _ ___/ /\|   zZz
     ,;'( )__, )  ~
    //  //   '--;
    '   \     | ^
         ^    ^
"""
}

# Fish Frames
FISH_FRAMES = {
    "awake": r"""
       /\
    _/./
 ,-'    `-:..-'/
: o )      _  (
"`-....,--; `-.\
    `'
""",
    "happy": r"""
       /\      ♥
    _/./     ♥
 ,-'    `-:..-'/  ♥
: ^ )      _  (
"`-....,--; `-.\
    `'
""",
    "unhappy": r"""
       /\      ☁
    _/./     ☂
 ,-'    `-:..-'/  .
: T )      _  (
"`-....,--; `-.\
    `'
""",
    "blink": r"""
       /\
    _/./
 ,-'    `-:..-'/
: - )      _  (
"`-....,--; `-.\
    `'
""",
    "sleeping": r"""
       /\    zZz
    _/./     zZz
 ,-'    `-:..-'/
: - )      _  (
"`-....,--; `-.\
    `'
"""
}

# Bird Frames
BIRD_FRAMES = {
    "awake": (
        "   , _ ,\n"
        "  ( o o )\n"
        " /'` ' `'\\\n"
        " |'''''''|\n"
        " |\\\\'''//|\n"
        "    \"\"\"\n"
    ),
    "happy": (
        "   , _ ,     ♥\n"
        "  ( ^ ^ )    ♥\n"
        " /'` ' `'\\   ♥\n"
        " |'''''''|\n"
        " |\\\\'''//|\n"
        "    \"\"\"\n"
    ),
    "unhappy": (
        "   , _ ,     ☁\n"
        "  ( T T )    ☂\n"
        " /'` ' `'\\   .\n"
        " |'''''''|\n"
        " |\\\\'''//|\n"
        "    \"\"\"\n"
    ),
    "blink": (
        "   , _ ,\n"
        "  ( - - )\n"
        " /'` ' `'\\\n"
        " |'''''''|\n"
        " |\\\\'''//|\n"
        "    \"\"\"\n"
    ),
    "sleeping": (
        "   , _ ,    zZz\n"
        "  ( - - )    zZz\n"
        " /'` ' `'\\\n"
        " |'''''''|\n"
        " |\\\\'''//|\n"
        "    \"\"\"\n"
    )
}
#Turtle Frames
TURTLE_FRAMES = {
    "awake": r"""
      _____     ____
     /      \  |  o |
    |        |/ ___\|
    |_________/
    |_|_| |_|_|
""",
    "happy": r"""
      _____     ____     ♥
     /      \  |  ^ |    ♥
    |        |/ ___\|    ♥
    |_________/
    |_|_| |_|_|
""",
    "unhappy": r"""
      _____     ____     ☁
     /      \  |  T |    ☂
    |        |/ ___\|    .
    |_________/
    |_|_| |_|_|
""",
    "blink": r"""
      _____     ____
     /      \  |  - |
    |        |/ ___\|
    |_________/
    |_|_| |_|_|
""",
    "sleeping": r"""
      _____     ____    zZz
     /      \  |  - |    zZz
    |        |/ ___\|
    |_________/
    |_|_| |_|_|
"""
}

FRAMES_BY_SPECIES = {
    "Cat": CAT_FRAMES,
    "Dog": DOG_FRAMES,
    "Horse": HORSE_FRAMES,
    "Fish": FISH_FRAMES,
    "Bird": BIRD_FRAMES,
    "Turtle": TURTLE_FRAMES,
}
