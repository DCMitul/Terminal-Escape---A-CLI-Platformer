import os
import json
from pathlib import Path as pth
import sys


try:
    import blessed
except ImportError:
    print("It seems like the required library 'blessed' is not installed. Please install it by running 'pip install blessed' and run the program again.")



# print(os.get_terminal_size())     # This is supposed to print the number of columns and rows the currently opened terminal has


# print('''
# ##############################
# #                            #
# #                            #
# #                            #
# #                            #
# #                            #
# #                            #
# #                            #
# ##############################
# ''')

# I used the above to test the dimensions that would fit well
# 10:3 is the current final as saved in the defualtconfig constant(column:row)


# The two functions which are responsible for managing everything about the congif file
def inicofig():
    if not CONFIGPATH.exists():
        with CONFIGPATH.open("w", encoding="utf-8") as f:
            json.dump(DEFUALTCONFIG,f,indent=4)
        return True
    elif CONFIGPATH.exists():
        return True
    else:
        print("There was a problem in initializing the config, please try again. If the problem persists, open an issue on github.")
        os._exit(0)

# Please dont ask me why 'hconfig', that somehow just became the name of every config reading function I've ever made
def hconfig(action,key,value=None):
    action, key = action.lower(), key.lower()
    if action == 'w' and key =='all':
        print("The 'all' key is only accepted when reading from the config.")
        os._exit(0)
    if inicofig():
        if action == 'r':
            with CONFIGPATH.open(action, encoding="utf-8") as f:
                temp = json.load(f)
                if key != "all":
                    try:
                        temp = temp[key]
                    except KeyError:
                        print("The key you specified was not found in the config. Key you specified -", key)
                        print("Keys in the config -", list(temp.keys()))
                        os._exit(0)
                elif key == 'all':
                    pass
                return temp
        elif action == 'w':
            tempp = hconfig('r','all')
            tempp[key] = value
            with CONFIGPATH.open(action, encoding="utf-8") as f:
                json.dump(tempp,f,indent=4)
            if hconfig('r',key) == value:
                return True
            else:
                print("There was an error in writing to config, please restart the program. If the error persists, open an issue on github.")
                os._exit(0)
                
        else:
            print("Unsupported action value specified,", action)
            print("Action value must be either 'r' or 'w'.")
            os._exit(0)



# n is the number of columns the game would use and nn is the number of rows
# def getbordersize():
#     if SIZE[0] < 80 or SIZE[1] < 24:
#         print("Sorry the terminal width and/or height are too less. Try increasing the window size or decreasing the font size and try again.")
#         os._exit(0)
#     elif SIZE[0]/SIZE[1] == hconfig('r','aspect')[0]/hconfig('r','aspect')[1]:
#         return(SIZE[0],SIZE[1])
#     else:
#         temp = hconfig('r','aspect')
#         while True:
#             if temp[0] <= SIZE[0] and temp[1] <= SIZE[1]:
#                 temp = [temp[0] + hconfig('r','aspect')[0], temp[1]+hconfig('r','aspect')[1]]
#                 print(temp)
#                 continue
#             else:
#                 temp = [temp[0]-hconfig('r','aspect')[0],temp[1]-hconfig('r','aspect')[1]]
#                 break
#         return(temp[0],temp[1])

def getbordersize():
    if SIZE[0] < hconfig('r','min')[0] or SIZE[1] < hconfig('r','min')[1]:
        print("Sorry the terminal width and/or height are too less. Try increasing the window size or decreasing the font size and try again.")
        os._exit(0)
    else:
        temp = hconfig('r','aspect')
        while True:
            if temp[0] < SIZE[0] and temp[1] < SIZE[1]:
                temp = [temp[0] + hconfig('r','aspect')[0], temp[1]+hconfig('r','aspect')[1]]
                # print(temp)
                continue
            else:
                temp = [temp[0]-hconfig('r','aspect')[0],temp[1]-hconfig('r','aspect')[1]]
                break
        return(temp[0] + 1,temp[1] + 1)
        # print(temp[0],temp[1])
        # temp = [temp[0]+1,temp[1]+1]
        # print(temp[0],temp[1])

# n is the number of columns the border would use and nn is the number of rows
def makeborder(n,nn):
    border = hconfig('r','border')
    body = hconfig('r','body')
    for i in range(1,nn+1):
        if i == 1 or i == nn:
            print(border * n)
        else:
            print(border + (body * (n-2)) + border)



term = blessed.Terminal()
MAINFILE = pth(__file__).resolve().parent
CONFIGPATH = (MAINFILE / "config.json")
# print(MAINFILE, CONFIGPATH)
SIZE = (term.width,term.height)

# Escape codes (copy pasted them from somewhere on google)
ENTER_ALT_SCREEN = "\033[?1049h"
EXIT_ALT_SCREEN = "\033[?1049l"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"
HOME_CURSOR = "\033[H"                # Moves the cursor to the top left corner of the screen

# Below is the default config that will initialize upon first launch. Here is what the keys mean -
# aspect is the aspect ratio the body will have(not the border)
# name is the name of the terminal window when the script is running
# min is the minimum window size the terminal has to be for the game to run
# border is the charector used to make the border
# body is the charector used to make the body
DEFUALTCONFIG = {
    "aspect": (10,3),
    "name": "Terminal Escape",
    "min": (80,24),
    "border": "=",
    "body": " "
}
inicofig()

BORDERSIZE = getbordersize()






sys.stdout.write(HIDE_CURSOR + ENTER_ALT_SCREEN)
sys.stdout.flush()

try:
    print(term.set_window_title(hconfig('r','name')))
    makeborder(BORDERSIZE[0],BORDERSIZE[1])
    a = int(input("hi"))

finally:
    sys.stdout.write(EXIT_ALT_SCREEN + SHOW_CURSOR)
    sys.stdout.flush()



