import time
from pathlib import Path as pth


# custom file imports
# from scripts.constants 
from scripts.config import inicofig, hconfig


inicofig()


FPS = hconfig('r','fps')
FRAMETIME = 1/FPS

print(FPS, FRAMETIME)


