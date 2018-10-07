from LocoManager import VirtualLocoManager, DCC_LocoManager
from Common import *

from test_CommandStation import cs

import time

def test_VirtualLocoManager() :

    lm = VirtualLocoManager()
    print str(lm), repr(lm)

    loco = lm.provideLoco("Emma", "Number")
    print str(loco), repr(loco)

    assert loco.speed == 0
    assert loco.dir == Direction.FORWARDS

    loco.speed = "Speed of Light"
    assert loco.speed == "Speed of Light"

    loco.dir = Direction.BACKWARDS
    assert loco.dir == Direction.BACKWARDS

def test_DCC_LocoManager(cs) :

    lm = DCC_LocoManager(cs)
    print str(lm), repr(lm)

    loco = lm.provideLoco("Emma", 1)
    print str(loco), repr(loco)

    assert loco.speed == 0
    assert loco.dir == Direction.FORWARDS

    loco.speed = 127
    assert loco.speed == 126

    loco.speed = 1
    assert loco.speed == 1


    loco.dir = Direction.BACKWARDS
    assert loco.dir == Direction.BACKWARDS

    lm.start()
    time.sleep(1)
    #lm.stop()
    lm.running = False


    
