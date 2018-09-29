from Rulebook import Rulebook

import logging as log


class Driver :
    """Abstraction of the driver of a train
    - sights signals
    - operates the loco accordingly

    Currently it is infact a train observer interest in those train events a driver would observe.
    """
    
    def __init__(self, name) :
        self.name = name

    def __repr__(self) :
        return "(Driver {})".format(self.name)

    def sightDistant(self, aspect) :

        log.info("{}: Sight {} at distance.".format(self, aspect))

    def sightSignal(self, aspect) :

        log.info("{}: Sight {}.".format(self, aspect))

class AutoDriver(Driver) :
    """
    A class that automatically sends speed commands to the loco
    """
    def __init__(self, name, loco) :
        Driver.__init__(self,name)
        self.loco = loco

    
    def sightDistant(self, aspect) :
        self.loco.speed = Rulebook.distantSpeedSignalled(aspect)

    def sightSignal(self, aspect) :
        self.loco.speed = Rulebook.speedSignalled(aspect)
