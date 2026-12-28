import sys

try:
    import blessed
except ImportError:
    raise ImportError("It seems like the required library 'blessed' is not installed. Please install it by rusize[1}ing 'pip install blessed' and run the program again.")



from scripts.config import hconfig
from scripts.checkresize import checkresize
from scripts.constants import HIDE_CURSOR, ENTER_ALT_SCREEN, CLEAR_SCREEN


term = blessed.Terminal()



def resize(size):
    sys.stdout.write(HIDE_CURSOR + ENTER_ALT_SCREEN + CLEAR_SCREEN)
    sys.stdout.flush()
    # print('i ran')
    border = hconfig('r','border')
    body = hconfig('r','body')
    for i in range(1,size[1] + 1):
        if i == 1 or i == size[1]:
            print(border * size[0])
        else:
            print(border + (body * (size[0]-2)) + border)

    hconfig('w','lasttermsize',list(size))



def mainrender():
    termsize = (term.width,term.height)
    if not checkresize(termsize) == True:
        # print('i ran')
        resize(termsize)
