""" 
TODO: Create intermediate class that translates aspects to speeds?
TODO: Create a Driver class?
"""

import logging as log


class Train() :
    """Abstraction of a train. 
    """

    def __init__(self, name) :
        """Create a new train. 
        """

        # convenience
        self.name = name

        # on creation:
        # self.loco = loco
        self.driver = None

        # dynamic state:
        # any?
        self.block = None

    def __repr__(self) :
        sb = ["Train(", self.name,
              ",", str(self.block),
              ")"]
        return " ".join(sb)

    def __str__(self) :
        return "Train({})".format(self.name)

    def addDriver(self, driver) :
        self.driver = driver

    def entering(self, block) :
        """ Called when this train enters a block.
        """
        self.block = block
        if self.driver : self.driver.sightDistant(self.block.upSignal.aspect)

    def entered(self, block) :
        """Called when this train has entered a block.
        """
        if self.block != block :
            self.block = block
            log.warn("{}: Unexpectedly entered block.")

        if self.driver: self.driver.sightSignal(self.block.upSignal.aspect)

    def leaving(self, block) :
        """Called when this train is leaving a block.
        So far nothing to do -- no need to look back yet.
        """
        pass
        # or remove yourself as an observer of the starting signal.
        # that has to happen earlier!

    def left(self, block) :
        """ called when this train has left a block
        So far nothing to do
        """
        pass
