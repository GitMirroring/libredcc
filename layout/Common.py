from enum import Enum

class Direction(Enum) :
        UNKNOWN = -1
        FORWARDS = 0
        BACKWARDS = 1

class Speed(Enum):
        #LINE = -2
        #ROUTE = -1
        STOP = 0
        SHUNTING = 10
        SLOW = 20
        MID = 30
        

