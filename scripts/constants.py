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





# Below is the default config that will initialize upon first launch. Here is what the keys mean -
# aspect is the aspect ratio the body will have(not the border)
# name is the name of the terminal window when the script is running
# min is the minimum window size the terminal has to be for the game to run
# border is the charector used to make the border
# body is the charector used to make the body
# fps is the frame rate the game is 'supposed' to run at
# anything lower is misc data that the game might need
DEFUALTCONFIG = {
    "aspect": (10,3),
    "name": "Terminal Escape",
    "min": (80,24),
    "border": "=",
    "body": " ",
    "fps": 60,
    "enteralt": ENTER_ALT_SCREEN,
    "exitalt": EXIT_ALT_SCREEN,
    "hidecursor": HIDE_CURSOR,
    "showcursor": SHOW_CURSOR,
    "homecursor": HOME_CURSOR
}
