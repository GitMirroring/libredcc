""" Create intermediate class that translates aspects to speeds?
"""

class Train() :
    """Abstraction of a train. 
    A train must have a loco.
    """

    def __init__(self, name, loco) :
        """Create a new train. The trains has a name and a loco
        """

        # convenience
        self.name = name

        # on creation:
        self.loco = loco

        # dynamic state:
        # any?
        # self.block = None

    def __repr__(self) :
        sb = ["Train(", self.name, ",",
             self.loco,
             ")"]
        return " ".join(sb)

    def sightDistant() :

        loco.speed = block.upSignal.aspect.value.distantSpeed

    def sightSignal() :

        loco.speed = block.upSignal.aspect.value.speed
        if self.block.upSignal.aspect == Signal.Aspect.STOP :
            self.block.upSignal.observeOneTime(self.sightSignal)
            # TODO be sure to remove listener if the train is removed from the layout.

    def entering(block) :
        """ Called when this train enters a block.
        """
        self.block = block
        signalledSpeed = self.block.upSignal.sightDistant()
        log.info("Signalled Speed: {}".format(signalledSpeed)
        # add ourselves as a listener to the signal to receive signal updates

    def entered(block) :
        """Called when thistrain has entered a block.
        """
        if self.block != block :
            self.block = block
            log.warn("{}: Unexpectedly entered block.")

        self.block.upSignal.sight()

    def leaving(block) :
        """Called when this train is leaving a block.
        So far nothing to do -- no need to look back yet.
        """
        pass
        # or remove yourself as an observer of the starting signal.

    def left(block) :
        """ called when this train has left a block
        So far nothing to do --  o
        """
        pass
        
        
    
