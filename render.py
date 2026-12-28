import sys
from pathlib import Path

try:
    import blessed
except ImportError:
    raise ImportError("It seems like the required library 'blessed' is not installed. Please install it by rusize[1}ing 'pip install blessed' and run the program again.")



from scripts.config import hconfig
from scripts.checkresize import getbordersize
from scripts.constants import HIDE_CURSOR, ENTER_ALT_SCREEN, CLEAR_SCREEN, EXIT_ALT_SCREEN, HOME_CURSOR


term = blessed.Terminal()



def resize(size):
    sys.stdout.write(CLEAR_SCREEN + EXIT_ALT_SCREEN)
    sys.stdout.write(HIDE_CURSOR + ENTER_ALT_SCREEN + HOME_CURSOR)
    sys.stdout.flush()
    horizontalborderchar = hconfig('r','horizontalborder')
    verticalborderchar = hconfig('r','verticalborder')
    bodychar = hconfig('r','body')
    for i in range(1,size[1]+1):
        if i == 1 or i == size[1]:
            print(verticalborderchar + (horizontalborderchar * (size[0] - 2)) + verticalborderchar)
        else:
            print(verticalborderchar + (bodychar * (size[0]-2)) + verticalborderchar)


def renderlevel(level, bordersiz):
    charcode = hconfig('r','lvlcode')
    with open(Path(Path("data/gamedata/leveldata") / Path(level)), 'r') as level:
        leveldata = level.read().splitlines()

    scalex = (bordersiz[0]-2) // 30
    scaley = (bordersiz[1] - 2) // 9

    for y, row in enumerate(leveldata):
        for x, char in enumerate(row):
            if char.lower() == 'p':
                continue
            else:
                frag = charcode[char]
                scaled = frag * scalex

                for i in range(1,scaley):
                    sys.stdout.write(
                        term.move_xy((x*scalex)+1, (y*scaley)+1) + scaled
                        )
    sys.stdout.flush()
        




def mainrender(level=None):
    lvl = -1
    termsize = [term.width,term.height]
    lasttermsize = hconfig('r','lasttermsize')
    bordersize = getbordersize(termsize)
    if not (termsize == lasttermsize and lasttermsize != 0):
        if bordersize == False:
            sys.stdout.write(CLEAR_SCREEN + EXIT_ALT_SCREEN)
            sys.stdout.write(HIDE_CURSOR + ENTER_ALT_SCREEN + HOME_CURSOR)
            sys.stdout.flush()
            print("Sorry the terminal width and/or height are too less. Try increasing the window size or decreasing the font size and try again.")

        else:
            resize(bordersize)
        hconfig('w','lasttermsize',termsize)

    if (not lvl == level) and level != None and bordersize != False:
        levels = hconfig('r','levels')
        renderlevel(levels[str(level)],bordersize)
        lvl = level
















# def resize(size):
#     sys.stdout.write(HIDE_CURSOR + ENTER_ALT_SCREEN + CLEAR_SCREEN)
#     sys.stdout.flush()
#     # print('i ran')
#     border = hconfig('r','border')
#     body = hconfig('r','body')
#     for i in range(1,size[1] + 1):
#         if i == 1 or i == size[1]:
#             print(border * size[0])
#         else:
#             print(border + (body * (size[0]-2)) + border)

#     hconfig('w','lasttermsize',list(size))



# def mainrender():
#     termsize = (term.width,term.height)
#     if not checkresize(termsize) == True:
#         # print('i ran')
#         resize(termsize)
