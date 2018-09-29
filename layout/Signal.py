from enum import Enum

from Common import Speed
from Accessory import Lever

import logging as log

class Signal(object) :
    """High-level abstraction of a signal.
    """

    class Aspect(Enum) :
        """Aspects a signal can have -- not all signals will have all these aspects.
        """
        UNKNOWN = -1
        STOP = 0
        PROCEED = 1

    def __init__(self, name, lever=None, __aspect=Aspect.UNKNOWN) :
        """Create a signal with a human readable name that is
        connected to a lever to set and reset. 
        Lever may be none to indicate a viritual signal.
        """

        # for convenience
        self.name = name

        # fixed at creation
        self.lever = lever

        # dynamic state
        self.__aspect = __aspect
        self.owner = None

    def __str__(self) :
        return "Signal " + self.name + ": " + str(self.owner) + ", " + str(self.__aspect)

    def lock(self, route) :
        """
        Lock the signal for a given route if possible. If a signal is
        locked, only the given route is allowed to change the signal
        aspect.

        TODO put this into separate class and make it also take a state
        """
        if self.owner == None or self.owner == route:
            self.owner = route
            return True
        else :
            log.info("{} can't be locked by {}.".format(self, route))
            return False

    def unlock(self, route) :
        """
        Release this Signal from the route.
        """
        if route == self.owner :
            self.owner = None
        else :
            log.info("{} not held by {}.".format(route, self.owner))
            
    def set(self, __aspect) :
        """Set the aspect of this signal.

        TODO should we check for the route? Or trust on any callers to
        check whether they are can lock the signal?
        TODO this is the only hardware function -- shall we eliminate
        it here or only as dummy and override it in implementations
        (like 2 aspect, 3-aspect, 1-aspect signals etc?
        """
        
        if self.lever is not None:
            if __aspect == Signal.Aspect.PROCEED :
                self.lever = Lever.State.PULLED
            else :
                self.lever = Lever.State.RELEASED

        self.__aspect = __aspect
        log.debug("Set {}.".format(self, __aspect))
    def get(self) :
        return self.__aspect
    aspect = property(get,set, "Set signal aspect")
        
    def stop(self) :
        """Set this signal to the absolute stop aspect.
        """
        self.set(Signal.Aspect.STOP)
