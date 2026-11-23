import os
import json
from pathlib import Path as pth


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
# 10:3 is the current final (column:row)
ASPECTRATIO = [10,3]

def inicofig():
    if not CONFIGPATH.exists():
        with CONFIGPATH.open("w") as f:
            pass



# n is the number of columns the game would use and nn is the number of rows
# def getbordersize():
#     if SIZE[0] < 80 or SIZE[1] < 24:
#         print("Sorry the terminal width and/or height are too less. Try increasing the window size or decreasing the font size and try again.")
#         os._exit(0)
#     elif SIZE[0]/SIZE[1] == ASPECTRATIO[0]/ASPECTRATIO[1]:
#         return(SIZE[0],SIZE[1])
#     else:
#         temp = ASPECTRATIO
#         while True:
#             if temp[0] <= SIZE[0] and temp[1] <= SIZE[1]:
#                 temp = [temp[0] + ASPECTRATIO[0], temp[1]+ASPECTRATIO[1]]
#                 print(temp)
#                 continue
#             else:
#                 temp = [temp[0]-ASPECTRATIO[0],temp[1]-ASPECTRATIO[1]]
#                 break
#         return(temp[0],temp[1])

def getbordersize():
    if SIZE[0] < MINSIZE[0] or SIZE[1] < MINSIZE[1]:
        print("Sorry the terminal width and/or height are too less. Try increasing the window size or decreasing the font size and try again.")
        os._exit(0)
    else:
        temp = ASPECTRATIO
        while True:
            if temp[0] < SIZE[0] and temp[1] < SIZE[1]:
                temp = [temp[0] + ASPECTRATIO[0], temp[1]+ASPECTRATIO[1]]
                print(temp)
                continue
            else:
                temp = [temp[0]-ASPECTRATIO[0],temp[1]-ASPECTRATIO[1]]
                break
        return(temp[0] + 1,temp[1] + 1)
        # print(temp[0],temp[1])
        # temp = [temp[0]+1,temp[1]+1]
        # print(temp[0],temp[1])


def makeborder(n,nn):
    for i in range(1,nn+1):
        if i == 1 or i == nn:
            print(ROWCHAR * n)
        else:
            print(ROWCHAR + (EMPTYCHAR * (n-2)) + ROWCHAR)



term = blessed.Terminal()
MAINFILE = pth(__file__).resolve().parent
CONFIGPATH = (MAINFILE / "config.json")
# print(MAINFILE, CONFIGPATH)
SIZE = (term.width,term.height)

# Below is the default config that will initialize upon first launch. Here is what the keys mean -
# aspect is the aspect ratio the body will have(not the border)
# name is the name of the terminal window when the script is running
# min is the minimum window size the terminal has to be for the game to run
# border is the charector used to make the border
# body is the charector used to make the body
DEFUALTCONFIG = {
    "aspect": (10,3),
    "name": "Terminal Escape",
    "border": (80,24),
    "row": "=",
    "body": " "
}


BORDERSIZE = getbordersize()
print(term.set_window_title(WINDOWNAME))


makeborder(BORDERSIZE[0],BORDERSIZE[1])