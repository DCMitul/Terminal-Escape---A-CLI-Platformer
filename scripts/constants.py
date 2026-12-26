# This file is supposed to have all the constants used throughout the project

from pathlib import Path 


PROJECTPATH = Path(__file__).resolve().parent.parent
CONFIGPATH = Path(PROJECTPATH / 'data/gamedata')



# Escape codes (copy pasted them from somewhere on google)
ENTER_ALT_SCREEN = "\033[?1049h"
EXIT_ALT_SCREEN = "\033[?1049l"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"
HOME_CURSOR = "\033[H"                 # Moves the cursor to the top left corner of the screen
CLEAR_SCREEN = "\033[2J"






