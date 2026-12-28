from pathlib import Path
import json

from scripts.constants import CONFIGPATH, ENTER_ALT_SCREEN, EXIT_ALT_SCREEN, HOME_CURSOR, HIDE_CURSOR, SHOW_CURSOR



# The two functions which are responsible for managing everything about the congif file
def inicofig():
    if not configpath.exists():
        with configpath.open("w", encoding="utf-8") as f:
            json.dump(DEFUALTCONFIG,f,indent=4)
        return True
    elif configpath.exists():
        return True
    else:
        raise RuntimeError("There was a problem in initializing the config, please try again. If the problem persists, open an issue on github.")


# Please dont ask me why 'hconfig', that somehow just became the name of every config reading function I've ever made
def hconfig(action,key,value=None):
    action, key = action.lower(), key.lower()
    if action == 'w' and key =='all':
        raise ValueError("The 'all' key is only accepted when reading from the config.")
    if inicofig():
        if action == 'r':
            with configpath.open(action, encoding="utf-8") as f:
                temp = json.load(f)
                if key != "all":
                    try:
                        temp = temp[key]
                    except KeyError:
                        print("The key you specified was not found in the config. Key you specified -", key)
                        print("Keys in the config -", list(temp.keys()))
                        raise ValueError
                elif key == 'all':
                    pass
                return temp
        elif action == 'w':
            tempp = hconfig('r','all')
            tempp[key] = value
            with configpath.open(action, encoding="utf-8") as f:
                json.dump(tempp,f,indent=4)
            if hconfig('r',key) == value:
                return True
            else:
                raise RuntimeError("There was an error in writing to config, please restart the program. If the error persists, open an issue on github.")
                
        else:
            print("Unsupported action value specified,", action)
            raise ValueError("Action value must be either 'r' or 'w'.")






CONFIGNAME = "info.json"







# You generally wont need to change anything below(pls dont change anything below or everything might break)


configpath = Path(CONFIGPATH / CONFIGNAME)


# Below is the default config that will initialize upon first launch. Here is what the keys mean -
# aspect is the aspect ratio the body will have(not the border)
# name is the name of the terminal window when the script is running
# min is the minimum window size the terminal has to be for the game to run
# border is the charector used to make the border
# body is the charector used to make the body
# fps is the frame rate the game is 'supposed' to run at
# anything lower is misc data that the game might need
DEFUALTCONFIG = {
    "aspect": [30,9],
    "name": "Terminal Escape",
    "min": [90,27],
    "horizontalborder": "=",
    "verticalborder": "|",
    "body": " ",
    "fps": 60,
    "enteralt": ENTER_ALT_SCREEN,
    "exitalt": EXIT_ALT_SCREEN,
    "hidecursor": HIDE_CURSOR,
    "showcursor": SHOW_CURSOR,
    "homecursor": HOME_CURSOR,
    "lasttermsize": [],
    "levels": {
        '0': 'testlvl.txt'
    },
    "lvlcode": {
        '#': '_',
        '-': ' '
    }
}

