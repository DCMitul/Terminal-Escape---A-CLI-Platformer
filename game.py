import time
from pathlib import Path as pth
import sys


# custom file imports
from scripts.config import inicofig, hconfig
from render import mainrender
from scripts.constants import EXIT_ALT_SCREEN, SHOW_CURSOR

inicofig()


FPS = hconfig('r','fps')
FRAMETIME = 1/FPS

print(FPS, FRAMETIME)



try:
    # The Main Game Loop
    while True:
        begin = time.perf_counter()
        
        mainrender(0)


        finish = time.perf_counter() - begin
        time.sleep(max(0,FRAMETIME - finish))
finally:
    hconfig('w','lasttermsize',[0,0])
    sys.stdout.write(EXIT_ALT_SCREEN + SHOW_CURSOR)
    sys.stdout.flush()