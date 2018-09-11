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
from Points import Signal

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
        True. 
        """

        # For human convenience
        self.name = name

        # Fields fixed a construction
        self.down = down
        self.up = up
        self.interlocking = interlocking
        # self.state = Route.State.AVAILABLE # TODO: do we need this
        # variable?

        # Dynamic fields
        self.train = None

    def __str__(self) :
        # return "Route " + self.name + ": " + str(self.state) + ", "
        # + self.train
        return "Route(" + self.name + ", " + str(self.train) + ")"

    def __acquireResources(self) :
        """Locks resources in states required for the route.
        """
        locked = { r for r in self.interlocking.keys() if r.lock(self, self.interlocking[r]) == True }

        # all locked?
        if len(locked) == len(self.interlocking) :
            return True

        # unwind partially locked resources:
        for k in locked :
            k.unlock(self)

        unavailable = set(self.interlocking) - locked;
        for r in unavailable :
            log.info(
                """Could not acquire resources {} in state {} for route {} held by {}.
                """.format(r, self.interlocking[r], self, r.owners))
        return False

    def set(self) :
        """
        set the route for the train in the up direction
        """

        # Route available?
        if self.train is not None :
            log.info("{} already set".format(self))
            return False

        # Does up block have a train?
        if self.down.state == Block.State.FREE or self.down.train is None :
            log.info("Starting block {} does not have a train for {}".format(self.down, self))
            return False
            # Alternatively acquire the route for None, and do not set the sensor events?
        self.train = self.down.train


        #acquired = set()

        # Target block available? 
        if self.up.reserve(train) == False :
            log.info("{} held by {}.".format(self.up, self.train))
            return False

        # Starting signal available?
        if self.down.upSignal is not None and self.down.upSignal.lock(self) == False :
            log.info("{} held by other.".format(self.down.upSignal))
            self.up.release(self.train)
            self.train = None
            return False

        # Interlocked resources available?
        if self.__acquireResources() is False:
            if self.down.Signal is not None : self.down.upSignal.unlock(self)
            self.up.release(self.train)
            self.train = None
            return False
                        
        # Provide for train leaving starting block:
        self.up.downSensor.executeOnce(
            self.down.onTrainLeaving
        )
        # Provide for train entering destination block:
        self.up.downSensor.executeOnce(
            self.up.onTrainEntering
        )
        # Provide for train having left starting block:
        self.up.upSensor.executeOnce(
            self.down.onTrainLeft
        )
        # Provide for train having entered destination block:
        self.up.upSensor.executeOnce(
            self.up.onTrainEntered
        )
        # Provide for reset of this route
        self.up.upSensor.executeOnce(
            self.reset
        )
        log.info("{} set".format(self))

    def reset() :

        # remove any pending actions if they haven't fired before:

        XXXX

        # Provide for train leaving starting block:
        self.up.downSensor.executeOnce(
            self.down.onTrainLeaving
        )
        # Provide for train entering destination block:
        self.up.downSensor.executeOnce(
            self.up.onTrainEntering
        )
        # Provide for train having left starting block:
        self.up.upSensor.executeOnce(
            self.down.onTrainLeft
        )
        # Provide for train having entered destination block:
        self.up.upSensor.executeOnce(
            self.up.onTrainEntered
        )
        # Provide for reset of this route
        self.up.upSensor.executeOnce(
            self.reset
        )

        


        
        
        
    def unlock(self) :
        """TODO Naming is unfortunate -- as all other resources use this
           for interlocking
        """
        
        for r in self.interlocking.keys() :
            r.unlock(self)

    XXX check release whether it releaded all resources. and include
    way to reset or revoke a route! 

    def release(self, dummy) :
        """
        TODO: does it make sense for the block to be unlocked? -- perhaps only if 
        The train is really there? -- ie the route wasn't taken backm but really run.
        """

        self.unlock()
        if self.down.upSignal is not None :
            self.down.upSignal.unlock(self)
        self.up.unlock(self.train) # 
        self.train = None

        log.debug("{} released.".format(self))


