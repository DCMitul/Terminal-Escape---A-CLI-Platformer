import os
import json
from pathlib import Path as pth
import sys
import threading
import time


try:
    import blessed
except ImportError:
    print("It seems like the required library 'blessed' is not installed. Please install it by running 'pip install blessed' and run the program again.")
    os._exit(0)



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


def render():
    pass




term = blessed.Terminal()
MAINFILE = 
CONFIGPATH = (MAINFILE / "data/gamedata/config.json")
# print(MAINFILE, CONFIGPATH)
SIZE = (term.width,term.height)


             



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



