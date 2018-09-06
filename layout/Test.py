from Sprog import Sprog
from LocoManager import DCCLocoManager


cs = Sprog("/dev/ttyACM0")
lm = DCCLocoManager(cs)

loco = lm.provideLoco("E3", 1)
