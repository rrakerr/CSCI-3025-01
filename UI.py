"""
UI.py

Console UI for the Virtual Pet Simulator.
"""

# Import built-in modules used for output and timing
import sys
import time
from datetime import datetime

# Import the ASCII frames dictionary
from animal_frames import FRAMES_BY_SPECIES


def _cursor_to(row, col):
    """
    Moves cursor to a desired row and column.

    :Parameters:
    row (int): Row number (1-based)
    col (int): Column number (1-based)

    :Returns:
    None
    """

    # Write an ANSI escape sequence to move the cursor
    sys.stdout.write(f"\033[{row};{col}H")


def _clear_line():
    """
    Clears the current line of the terminal.

    :Returns:
    None
    """

    # ANSI sequence that clears the entire current line
    sys.stdout.write("\033[2K")


def _hide_cursor():
    """
    Attempts to hide the cursor in the terminal.

    :Returns:
    None
    """

    # ANSI sequence to hide the cursor
    sys.stdout.write("\033[?25l")


def _show_cursor():
    """
    Shows the cursor in the terminal.

    :Returns:
    None
    """

    # ANSI sequence to show the cursor
    sys.stdout.write("\033[?25h")


def _flush():
    """
    Forces buffered output to be written to the terminal.

    :Returns:
    None
    """

    # Flush stdout so our UI updates appear immediately
    sys.stdout.flush()


# Fixed widths for the UI
ART_BOX_WIDTH = 60

# Fixed block sizes (we shrink ART_BOX_HEIGHT if the terminal is short)
TITLE_HEIGHT = 3
HEADER_HEIGHT = 1
BARS_HEIGHT = 3
MOOD_HEIGHT = 1
TIP_HEIGHT = 1
LOG_HEIGHT = 3
MENU_HEIGHT = 8
INPUT_HEIGHT = 1

# Starting rows (top of the screen)
TITLE_ROW = 1
HEADER_ROW = TITLE_ROW + TITLE_HEIGHT  # directly under title

# Art starts a couple lines below header
ART_TOP_ROW = HEADER_ROW + HEADER_HEIGHT + 1
ART_LEFT_COL = 1

# These are calculated in _compute_layout()
ART_BOX_HEIGHT = 12
BARS_TOP_ROW = 1
MOOD_ROW = 1
TIP_ROW = 1
LOG_TOP_ROW = 1
MENU_TOP_ROW = 1
INPUT_ROW = 1


def _get_terminal_rows():
    """
    Returns the current terminal row count for the height.

    :Returns:
    int: Terminal height in rows
    """

    # Try to use shutil to read the terminal size
    try:
        import shutil
        return shutil.get_terminal_size((80, 24)).lines

    # If that fails, return a safe default
    except Exception:
        return 24


def _compute_layout():
    """
    Compute the row positions based on the terminal size.

    :Returns:
    None
    """

    # Use globals because we are updating layout constants
    global ART_BOX_HEIGHT
    global BARS_TOP_ROW, MOOD_ROW, TIP_ROW, LOG_TOP_ROW, MENU_TOP_ROW, INPUT_ROW
    global LOG_HEIGHT, MENU_HEIGHT

    # Get the current terminal height
    term_rows = _get_terminal_rows()

    # Shrink blocks if terminal is too small
    min_art = 4
    max_art = 14
    min_menu = 6
    min_log = 1

    spacer_after_art = 1
    spacer_before_menu = 1

    # Start with the preferred sizes
    menu_h = MENU_HEIGHT
    log_h = LOG_HEIGHT

    # Keep trying until everything fits
    while True:

        # Compute how many rows are needed below the art
        rows_after_art = (
            spacer_after_art +
            BARS_HEIGHT +
            MOOD_HEIGHT +
            TIP_HEIGHT +
            log_h +
            spacer_before_menu +
            menu_h +
            INPUT_HEIGHT
        )

        # Determine how many rows we can give to the art
        available_for_art = term_rows - (ART_TOP_ROW - 1) - rows_after_art

        # Clamp the art height between min and max
        art_h = max(min_art, min(max_art, available_for_art))

        # Compute the top rows for each block
        bars_top = ART_TOP_ROW + art_h + spacer_after_art
        mood_row = bars_top + BARS_HEIGHT
        tip_row = mood_row + MOOD_HEIGHT
        log_top = tip_row + TIP_HEIGHT
        menu_top = log_top + log_h + spacer_before_menu
        input_row = menu_top + menu_h

        # If the input row is inside the terminal height, we fit
        if input_row <= term_rows:
            ART_BOX_HEIGHT = art_h
            LOG_HEIGHT = log_h
            MENU_HEIGHT = menu_h
            BARS_TOP_ROW = bars_top
            MOOD_ROW = mood_row
            TIP_ROW = tip_row
            LOG_TOP_ROW = log_top
            MENU_TOP_ROW = menu_top
            INPUT_ROW = input_row
            break

        # If we do not fit, shrink the menu first
        if menu_h > min_menu:
            menu_h -= 1
            continue

        # Then shrink the log
        if log_h > min_log:
            log_h -= 1
            continue

        # If still too tall, remove spacers
        if spacer_before_menu == 1 or spacer_after_art == 1:
            spacer_before_menu = 0
            spacer_after_art = 0
            continue

        # Last resort: accept cramped layout
        ART_BOX_HEIGHT = min_art
        LOG_HEIGHT = log_h
        MENU_HEIGHT = menu_h
        BARS_TOP_ROW = ART_TOP_ROW + ART_BOX_HEIGHT
        MOOD_ROW = BARS_TOP_ROW + BARS_HEIGHT
        TIP_ROW = MOOD_ROW + MOOD_HEIGHT
        LOG_TOP_ROW = TIP_ROW + TIP_HEIGHT
        MENU_TOP_ROW = LOG_TOP_ROW + LOG_HEIGHT
        INPUT_ROW = MENU_TOP_ROW + MENU_HEIGHT
        break


# Compute layout once when this module is imported
_compute_layout()


def _bar(label, value, width=20, max_value=100):
    """
    Creates a status bar for the UI.

    :Parameters:
    label (str): Label text
    value (int): Current value
    width (int): Bar width in characters
    max_value (int): Max value for the bar

    :Returns:
    str: Formatted bar string
    """

    # Clamp the value so it stays within the valid range
    value = max(0, min(max_value, int(value)))

    # Convert the value into a number of filled blocks
    filled = int((value / max_value) * width)

    # The remainder will be empty blocks
    empty = width - filled

    # Return the formatted bar
    return f"{label:<10}[{'#' * filled}{'.' * empty}] {value:>3}/{max_value}"


# If the Pet.species doesn't match the art dictionary, map it here.
_SPECIES_ALIAS = {
    "Owl": "Bird",
}


def _determine_base_mood(pet):
    """
    Determine a frame art to use based on the pet stats.

    :Parameters:
    pet: Pet object

    :Returns:
    str: Mood key
    """

    # If energy is low, show the sleeping frame
    if pet.energy <= 30:
        return "sleeping"

    # If hunger is high or happiness is low, show unhappy
    if pet.hunger >= 80 or pet.happiness <= 25:
        return "unhappy"

    # If happiness is decent and hunger is not too high, show happy
    if pet.happiness >= 60 and pet.hunger <= 65 and pet.energy >= 25:
        return "happy"

    # Otherwise show awake
    return "awake"


def _mood_with_blink(base_mood, frame_index, blink_rate):
    """
    Determines if the pet should blink in their mood. Sleeping does not blink.

    :Parameters:
    base_mood (str): Base mood key
    frame_index (int): Current frame index
    blink_rate (int): Blink every N frames

    :Returns:
    str: Mood key (possibly blink)
    """

    # Do not blink while sleeping
    if base_mood == "sleeping":
        return "sleeping"

    # Blink every N frames if blink_rate is enabled
    if blink_rate > 0 and frame_index % blink_rate == 0:
        return "blink"

    # Otherwise return the base mood
    return base_mood


def _normalize_art_to_box(art_text, box_height, box_width):
    """
    Orients the art of the pet to fit in the terminal.

    :Parameters:
    art_text (str): Raw ASCII art
    box_height (int): Target height
    box_width (int): Target width

    :Returns:
    list[str]: Normalized art lines
    """

    # Split the art into lines
    lines = art_text.splitlines()

    # If there are too many lines, crop
    if len(lines) > box_height:
        lines = lines[:box_height]

    # Pad each line to the width
    padded = []
    for line in lines:
        padded.append(line.ljust(box_width)[:box_width])

    # If there are too few lines, add blank ones
    while len(padded) < box_height:
        padded.append(" " * box_width)

    # Return the padded lines
    return padded


def _get_art_lines(species, mood_key):
    """
    Returns the ASCII art lines for the given species and mood.

    :Parameters:
    species (str): Pet species
    mood_key (str): Frame key

    :Returns:
    list[str]: Normalized art lines
    """

    # Apply the alias (example: Owl -> Bird)
    species = _SPECIES_ALIAS.get(species, species)

    # Find the frames for this species
    frames = FRAMES_BY_SPECIES.get(species)

    # If the species is not found, show a fallback
    if frames is None:
        return _normalize_art_to_box("(Unknown pet)", ART_BOX_HEIGHT, ART_BOX_WIDTH)

    # If the mood key is missing, fallback to awake
    if mood_key not in frames:
        mood_key = "awake"

    # Normalize the art so it always fits the reserved box
    return _normalize_art_to_box(frames[mood_key], ART_BOX_HEIGHT, ART_BOX_WIDTH)


# Cached state (so we don't redraw the same text constantly)
_UI_STARTED = False

# If the terminal size changes while the game is running, the reserved “blocks”
# can end up in the wrong place and you may see overlap/duplication.
_LAST_TERM_ROWS = None

# Small “temporary mood override” so actions (like resting) can show a
# specific frame even if the stats jump immediately.
_FORCE_MOOD_KEY = None
_FORCE_MOOD_UNTIL = 0.0

# Cache values so we can skip redrawing if nothing changed
_LAST_HEADER = None
_LAST_ART = None
_LAST_BARS = None
_LAST_MOOD = None
_LAST_TIP = None
_LAST_MENU = None

# Message buffer for the log
_LOG_LINES = ["", "", ""]


def init_ui(user):
    """
    Initializes the UI and reserves space for each section.

    :Parameters:
    user: User object

    :Returns:
    None
    """

    global _UI_STARTED
    global _LAST_HEADER, _LAST_ART, _LAST_BARS, _LAST_MOOD, _LAST_TIP, _LAST_MENU

    # Recompute layout in case terminal size changed
    _compute_layout()

    # Remember terminal size used for layout
    global _LAST_TERM_ROWS
    _LAST_TERM_ROWS = _get_terminal_rows()

    # Hide the cursor so the UI looks cleaner
    _hide_cursor()

    # Clear screen once (home + clear)
    sys.stdout.write("\033[H\033[J")

    # Title area
    _cursor_to(TITLE_ROW, 1)
    print("======================================================")
    print("                 VIRTUAL PET SIMULATOR                ")
    print("======================================================")

    # Header line area
    _cursor_to(HEADER_ROW, 1)
    print("".ljust(ART_BOX_WIDTH))

    # Art box area
    _cursor_to(ART_TOP_ROW, 1)
    for _ in range(ART_BOX_HEIGHT):
        print(" " * ART_BOX_WIDTH)

    # Bars area
    _cursor_to(BARS_TOP_ROW, 1)
    for _ in range(BARS_HEIGHT):
        print("".ljust(ART_BOX_WIDTH))

    # Mood line area
    _cursor_to(MOOD_ROW, 1)
    print("".ljust(ART_BOX_WIDTH))

    # Tip line area
    _cursor_to(TIP_ROW, 1)
    print("".ljust(ART_BOX_WIDTH))

    # Log area
    _cursor_to(LOG_TOP_ROW, 1)
    for _ in range(LOG_HEIGHT):
        print("".ljust(ART_BOX_WIDTH))

    # Menu area
    _cursor_to(MENU_TOP_ROW, 1)
    for _ in range(MENU_HEIGHT):
        print("".ljust(ART_BOX_WIDTH))

    # Input line area
    _cursor_to(INPUT_ROW, 1)
    print("".ljust(ART_BOX_WIDTH))

    # Flush everything to the terminal
    _flush()

    # Reset caches so first update draws everything
    _UI_STARTED = True
    _LAST_HEADER = None
    _LAST_ART = None
    _LAST_BARS = None
    _LAST_MOOD = None
    _LAST_TIP = None
    _LAST_MENU = None

    # Draw initial state
    update_ui(user, frame_index=1)


def update_ui(user, frame_index, blink_rate=6):
    """
    Updates the UI in-place so the terminal does not scroll.

    :Parameters:
    user: User object
    frame_index (int): Frame counter used for blinking
    blink_rate (int): Blink every N frames (0 disables blinking)

    :Returns:
    None
    """

    # If init has not run yet, run it
    if not _UI_STARTED:
        init_ui(user)
        return

    # If the terminal height changed, rebuild the UI
    global _LAST_TERM_ROWS
    current_rows = _get_terminal_rows()
    if _LAST_TERM_ROWS is None:
        _LAST_TERM_ROWS = current_rows
    if current_rows != _LAST_TERM_ROWS:
        init_ui(user)
        _LAST_TERM_ROWS = current_rows

    # Grab the pet reference
    pet = user.pet

    # Update header
    _update_header(user.user_name, pet.name, pet.species)

    # Determine which mood frame to show
    base_mood = _determine_base_mood(pet)

    # Apply a short forced mood (used for rest)
    global _FORCE_MOOD_KEY, _FORCE_MOOD_UNTIL
    if _FORCE_MOOD_KEY is not None and time.time() < _FORCE_MOOD_UNTIL:
        mood_key = _FORCE_MOOD_KEY
    else:
        _FORCE_MOOD_KEY = None
        mood_key = _mood_with_blink(base_mood, frame_index, blink_rate)

    # Update art
    art_lines = _get_art_lines(pet.species, mood_key)
    _update_art(art_lines)

    # Update bars
    _update_bars(pet.hunger, pet.energy, pet.happiness)

    # Update mood and tip
    mood_text = pet.mood_status()
    tip_text = "Your pet seems okay."
    if pet.needs_assistance():
        tip_text = "Try feeding, resting, or playing!"

    _update_mood_tip(mood_text, tip_text)

    # Update the menu
    _update_menu()

    # Flush output
    _flush()


def _update_header(user_name, pet_name, species):
    """
    Updates the header line and includes a clock.

    :Parameters:
    user_name (str): Username string
    pet_name (str): Pet name string
    species (str): Pet species string

    :Returns:
    None
    """

    global _LAST_HEADER

    # Build the time string
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Build the header text
    text = f"Time: {now_str} | User: {user_name} | Pet: {pet_name} the {species}"

    # If unchanged, do not redraw
    if text == _LAST_HEADER:
        return

    # Draw the header line
    _cursor_to(HEADER_ROW, 1)
    _clear_line()
    sys.stdout.write(text[:ART_BOX_WIDTH])

    # Cache it
    _LAST_HEADER = text


def _update_art(art_lines):
    """
    Updates the pet art box.

    :Parameters:
    art_lines (list[str]): Normalized ASCII art lines

    :Returns:
    None
    """

    global _LAST_ART

    # Join for comparison
    joined = "\n".join(art_lines)

    # If unchanged, skip
    if joined == _LAST_ART:
        return

    # Draw each art line in the reserved area
    for i, line in enumerate(art_lines):
        _cursor_to(ART_TOP_ROW + i, ART_LEFT_COL)
        _clear_line()
        sys.stdout.write(line)

    # Cache the new art
    _LAST_ART = joined


def _update_bars(hunger, energy, happiness):
    """
    Updates the stat bars.

    :Parameters:
    hunger (int): Hunger value
    energy (int): Energy value
    happiness (int): Happiness value

    :Returns:
    None
    """

    global _LAST_BARS

    # Build the bar lines
    lines = [
        _bar("Hunger", hunger),
        _bar("Energy", energy),
        _bar("Happy", happiness),
    ]

    # Join for caching
    joined = "\n".join(lines)

    # If unchanged, skip
    if joined == _LAST_BARS:
        return

    # Draw each bar line
    for i, line in enumerate(lines):
        _cursor_to(BARS_TOP_ROW + i, 1)
        _clear_line()
        sys.stdout.write(line[:ART_BOX_WIDTH])

    # Cache
    _LAST_BARS = joined


def _update_mood_tip(mood_text, tip_text):
    """
    Updates the mood and tip lines.

    :Parameters:
    mood_text (str): Mood description
    tip_text (str): Tip string

    :Returns:
    None
    """

    global _LAST_MOOD, _LAST_TIP

    # Update mood if changed
    if mood_text != _LAST_MOOD:
        _cursor_to(MOOD_ROW, 1)
        _clear_line()
        sys.stdout.write(("Mood: " + mood_text)[:ART_BOX_WIDTH])
        _LAST_MOOD = mood_text

    # Update tip if changed
    if tip_text != _LAST_TIP:
        _cursor_to(TIP_ROW, 1)
        _clear_line()
        sys.stdout.write(("Tip:  " + tip_text)[:ART_BOX_WIDTH])
        _LAST_TIP = tip_text


def _update_menu():
    """
    Updates the menu block.

    :Returns:
    None
    """

    global _LAST_MENU

    # Build the menu lines (matches your updated game logic)
    lines = []
    lines.append("MENU (type a number and press Enter)")
    lines.append("--------------------------------------")
    lines.append("1) Feed")
    lines.append("2) Play")
    lines.append("3) Rest")
    lines.append("4) Quit")

    # Join for caching
    menu_block = "\n".join(lines)

    # If unchanged, skip
    if menu_block == _LAST_MENU:
        return

    # Draw the menu area
    _cursor_to(MENU_TOP_ROW, 1)

    # Fill the reserved menu area line by line
    for i in range(MENU_HEIGHT):
        _clear_line()
        if i < len(lines):
            sys.stdout.write(lines[i][:ART_BOX_WIDTH])
        _cursor_to(MENU_TOP_ROW + i + 1, 1)

    # Cache
    _LAST_MENU = menu_block


def get_menu_command(user, frame_index, blink_rate=6):
    """
    Reads the main menu command.

    On Windows this uses msvcrt so the UI can keep updating while the user types.
    On other platforms it falls back to input().

    :Parameters:
    user: User object
    frame_index (int): Frame counter used for blinking
    blink_rate (int): Blink every N frames

    :Returns:
    tuple: (choice (str), frame_index (int))
    """

    # Valid menu options (matches your updated game logic)
    valid = ["1", "2", "3", "4"]

    # Use Windows-only non-blocking input when possible
    try:
        import msvcrt

    # Otherwise fall back to normal input
    except ImportError:
        _cursor_to(INPUT_ROW, 1)
        _clear_line()
        _show_cursor()
        _flush()
        choice = input("Choice: ").strip()
        _hide_cursor()
        return choice, frame_index

    # Buffer holds what the user typed so far
    buffer = ""

    # Show cursor while typing
    _show_cursor()

    # Loop until the user presses Enter with a valid choice
    while True:

        # Keep UI moving so blink updates and clock updates
        update_ui(user, frame_index, blink_rate=blink_rate)
        frame_index += 1

        # Draw the input line with the current buffer
        _cursor_to(INPUT_ROW, 1)
        _clear_line()
        sys.stdout.write("Choice: " + buffer)
        _flush()

        # If the user pressed a key, read it
        if msvcrt.kbhit():
            ch = msvcrt.getwch()

            # Enter key means submit
            if ch in ("\r", "\n"):
                choice = buffer.strip()
                buffer = ""
                _hide_cursor()

                # If valid choice, return it
                if choice in valid:

                    # If Rest was selected, force sleeping art briefly
                    if choice == "3":
                        global _FORCE_MOOD_KEY, _FORCE_MOOD_UNTIL
                        _FORCE_MOOD_KEY = "sleeping"
                        _FORCE_MOOD_UNTIL = time.time() + 1.2

                    return choice, frame_index

                # Otherwise show an error
                _cursor_to(INPUT_ROW, 1)
                _clear_line()
                sys.stdout.write("Please enter a valid option (1-4).")
                _flush()
                time.sleep(0.8)
                _show_cursor()

            # Backspace removes a character
            elif ch == "\b":
                buffer = buffer[:-1]

            # Special keys (like arrows) come as two-part codes
            elif ch in ("\x00", "\xe0"):
                _ = msvcrt.getwch()

            # Otherwise add normal characters
            else:
                if len(buffer) < 5:
                    buffer += ch

        # Small delay to reduce CPU usage
        time.sleep(0.15)


def _prompt_at_input(prompt_text):
    """
    Prompts the user for input on the reserved input line.

    :Parameters:
    prompt_text (str): Prompt text

    :Returns:
    str: User input
    """

    # Move to input row
    _cursor_to(INPUT_ROW, 1)

    # Clear the row
    _clear_line()

    # Show cursor for typing
    _show_cursor()

    # Flush so the prompt is visible
    _flush()

    # Read input normally
    value = input(prompt_text).strip()

    # Hide cursor again
    _hide_cursor()

    # Return the value
    return value


def _print_menu_block(lines):
    """
    Temporarily replaces the menu area with custom lines.

    :Parameters:
    lines (list[str]): Lines to display

    :Returns:
    None
    """

    global _LAST_MENU

    # Force next menu redraw
    _LAST_MENU = None

    # Start at the menu top
    _cursor_to(MENU_TOP_ROW, 1)

    # Fill each menu row
    for i in range(MENU_HEIGHT):
        _clear_line()
        if i < len(lines):
            sys.stdout.write(lines[i][:ART_BOX_WIDTH])
        _cursor_to(MENU_TOP_ROW + i + 1, 1)

    # Flush so it appears
    _flush()


def get_food_choice(pet):
    """
    Shows the food menu and returns the selected food key.

    :Parameters:
    pet: Pet object with FOOD dictionary

    :Returns:
    str | None: Selected key, or None if backing out
    """

    # Build a menu for the food choices
    lines = []
    lines.append("FOOD MENU (pick a number)")
    lines.append("--------------------------------------")

    # Get the keys for the FOOD dictionary
    keys = list(pet.FOOD.keys())

    # Add each option to the menu
    for k in keys:
        lines.append(f"{k}) {pet.FOOD[k][0]}")

    # Add a back option
    lines.append("")
    lines.append("Enter choice or 'b' to go back")

    # Display the menu block
    _print_menu_block(lines)

    # Prompt until valid input
    while True:
        choice = _prompt_at_input("Food choice: ").lower()
        if choice == "b":
            return None
        if choice in keys:
            return choice


def get_play_choice(pet):
    """
    Shows the play menu and returns the selected play key.

    :Parameters:
    pet: Pet object with PLAY dictionary

    :Returns:
    str | None: Selected key, or None if backing out
    """

    # Build a menu for the play choices
    lines = []
    lines.append("PLAY MENU (pick a number)")
    lines.append("--------------------------------------")

    # Get the keys for the PLAY dictionary
    keys = list(pet.PLAY.keys())

    # Add each option to the menu
    for k in keys:
        lines.append(f"{k}) {pet.PLAY[k][0]}")

    # Add a back option
    lines.append("")
    lines.append("Enter choice or 'b' to go back")

    # Display the menu block
    _print_menu_block(lines)

    # Prompt until valid input
    while True:
        choice = _prompt_at_input("Play choice: ").lower()
        if choice == "b":
            return None
        if choice in keys:
            return choice


def log_message(text):
    """
    Writes a message into the fixed log area.

    :Parameters:
    text (str): Message text

    :Returns:
    None
    """

    global _LOG_LINES

    # Append the new message
    _LOG_LINES.append(text)

    # Keep only the last N lines
    _LOG_LINES = _LOG_LINES[-LOG_HEIGHT:]

    # Draw each log line
    for i, line in enumerate(_LOG_LINES):
        _cursor_to(LOG_TOP_ROW + i, 1)
        _clear_line()
        sys.stdout.write(line[:ART_BOX_WIDTH])

    # Flush so messages show right away
    _flush()


def idle_blink(owner, frame_index, seconds=1.2, blink_rate=6):
    """
    Runs UI updates for a short time so animations can be seen.

    :Parameters:
    owner: User object
    frame_index (int): Current frame index
    seconds (float): Duration to keep updating
    blink_rate (int): Blink every N frames

    :Returns:
    int: Updated frame index
    """

    # Determine when to stop
    end_time = time.time() + seconds

    # Loop until time is up
    while time.time() < end_time:
        update_ui(owner, frame_index, blink_rate=blink_rate)
        frame_index += 1
        time.sleep(0.20)

    # Return updated frame index
    return frame_index


def shutdown_ui():
    """
    Restores the cursor and flushes output.

    :Returns:
    None
    """

    # Show cursor again
    _show_cursor()

    # Flush any remaining output
    _flush()