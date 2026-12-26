import time
from pathlib import Path as pth


# custom file imports
from scripts.config import inicofig, hconfig
from render import mainrender


inicofig()


FPS = hconfig('r','fps')
FRAMETIME = 1/FPS

print(FPS, FRAMETIME)



try:
    # The Main Game Loop
    while True:
        begin = time.perf_counter()
        
        mainrender()


        finish = time.perf_counter() - begin
        time.sleep(max(0,FRAMETIME - finish))
finally:
    hconfig('w','lasttermsize',(0,0))