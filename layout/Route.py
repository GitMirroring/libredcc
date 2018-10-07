#!/usr/bin/python
# -*- coding: latin-1 -*-

"""
 * \copyright Copyright 2018 André Grüning <libredcc@email.de>
 *
 * \license
 * This file is part of LibreDCC
 *
 * LibreDCC is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 *
 * LibreDCC is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with LibreDCC.  If not, see <http://www.gnu.org/licenses/>.
 *
"""


import logging as log

from enum import Enum

from Block import Block
from Signal import Signal

class Route :
    """Abstraction of a route.
    """

    #class State(Enum) :
    #    """TODO is this state needed?"""
    #    AVAILABLE = 0
    
    def __init__(self,
                 name,
                 down,
                 up,
                 interlocking = {} ) :
        """Create a new route.
        @param name of the route.
        @param down is the starting Block.
        @param up is the target Block.
        @param interlocking is a dict whose keys are layout resources
        and whose values describe the state that these resouces must
        have: For a route to be set, the call of lock(value) must return
        True for all resources.
        """

        # For human convenience
        self.name = name

        # Fields fixed at construction
        self.down = down
        self.up = up
        self.interlocking = interlocking
        # self.state = Route.State.AVAILABLE # TODO: do we need this
        # variable?

        # Dynamic fields
        self.train = None

    def __repr__(self) :
        return "Route(" + self.name + ", " + str(self.train) + ")"

    def __acquireResources(self) :
        """Lock resources in states required as per the interlocking table.
        """
        # not sure whether this works -- I think it does
        locked = [ lambda : r.unlock(self) for r in self.interlocking.keys() if r.lock(self, self.interlocking[r]) == True ]
        self.acquired.extend(locked)

        # all locked?
        if len(locked) == len(self.interlocking) :
            return True
        else:
            log.debug("{}: Could not lock all resources.")
            return False

    def set(self) :
        """
        Set the route in the up direction for the train that is or
        will be in the starting block. 
        """

        # Route available?
        if self.train is not None :
            log.info("{} already set".format(self))
            return False

        # Does starting the block have a train?
        if self.down.state == Block.State.FREE or self.down.train is None :
            log.info("Starting {} does not have a train for {}".format(self.down, self))
            return False
            # Alternatively acquire the route for None, and do not set the sensor events?

        self.train = self.down.train

        # Target block available? 
        if self.up.reserve(self.train) == False :
            log.info("{} not available.".format(self.up))
            self.reset()
            return False
        else :
            # register reservered block for later release.
            self.acquired = [lambda : self.up.unreserve(self.train)]

        # Starting signal available?
        if self.down.upSignal is not None :
            if self.down.upSignal.lock(self) == False :
                log.info("{} held by other.".format(self.down.upSignal))
                self.reset()
                return False
            else :
                # TODO: set signal to stop aspect?
                # register to be released at later stage.
                self.acquired.append(lambda :self.down.upSignal.unlock(self))

        # Interlocked resources available?
        if self.__acquireResources() is False:
            self.reset()
            return False
        else:
            # __aquireResource adds items to self.acquired itself
            pass
                        
        # Provide for train leaving starting block.
        # Provide for train entering destination block.
        self.up.downSensor.executeOnActive(
            self.down.onTrainLeaving,
            self.up.onTrainEntering,
        )

        # Provide for train having left starting block.
        # Provide for train having entered destination block.
        # Provide for reset of this route.
        self.up.upSensor.executeOnActive(
            self.down.onTrainLeft,
            self.up.onTrainEntered,
            self.reset
        )
        log.info("{} set".format(self))

    def reset(self) :

        # remove any pending actions if they haven't fired before:
        self.up.downSensor.cancelOnActive(
            self.down.onTrainLeaving,
            self.up.onTrainEntering
        )
        self.up.upSensor.cancelOnActive(
            self.down.onTrainLeft,
            self.up.onTrainEntered,
            self.reset
        )
        for release in reversed(self.acquired) : release()
        self.train = None
        self.acquired = None

        log.info("{} reset.".format(self))



