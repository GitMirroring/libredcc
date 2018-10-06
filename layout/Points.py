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

from enum import Enum
from Accessory import Lever

import logging as log

class MultiLockable() :
    """Abstraction of a layout resource such as points that can be
    acquired and locked by *multiple users* in the *same* state. 

    This is an abstract class, and it needs all extending classes to
    have a set method.
    """

    def __init__(self) :
        """Create a lockable resources.
        """
        self.owners = set()
        # self.state = None # state should be dealt with in any derived classes

    def __str__(self) :
        return str(self.owners) # + ", " + str(self.state)
        
    def lock(self, route, v) :
        """lock this resourse in state v for the route. If this
        MultiLocable is not locked in a different state by another
        owner, this function will switch the points on the layout.

        @return false if unsucessful
        """

        # if as desired, just add acquirer to the list of owners:
        if self.state == v :
            self.owners.add(route)
            return True;

        # if other owners, nothing we can do:
        if len(self.owners) != 0 :
            log.info("{} is already locked in different state.".format(self, self.owners))
            return False;

        # no other owner: need to set on the layout:
        self.owners.add(route)
        log.debug("Setting {} to {}.".format(self, v))
        return self.set(v) == v

    def unlock(self, owner) :
        """Release resouce, ie unlock. This is tantamount to removing
        owner from this list of owners.
        """
        self.owners.discard(owner)


class Points(object, MultiLockable) :
    """Abstraction of a set of points (AKA switch, turnout).
    """

    class State(Enum) :
        """States a point can take.
        """
        STRAIGHT = 0
        THROWN = 1
        UNKNOWN = -1

    def __init__(self, name, lever, __state=State.UNKNOWN) :
        """Create a new set of points that is connected to the layer
        by the given lever.
        @param name a human readable name for convenience.
        @param __state initial state of the set of points.
        """

        self.name = name
        self.__state = __state
        self.lever = lever

        MultiLockable.__init__(self)

        print self.lever


    def __repr__(self) :
        sb = ["Points(", str(self.name),
              ",", repr(self.owners),
              ", ", str(self.__state),
              "| ", MultiLockable.__str__(self),
              ")"]
        return ",".join(sb)
              
    def set(self, __state) :
        """
        Set this points to the given state.
        """

        log.debug("Set {} to state {}".format(self, __state))
        if __state == Points.State.STRAIGHT :
            self.lever.state = Lever.State.RELEASED
            self.__state = __state
        elif __state == Points.State.THROWN :
            self.lever.state = Lever.State.PULLED
            self.__state = __state
        else :
            log.warn("{}: Requested unknown state {}.".format(state, self))
        return self.__state
    def get(self) :
        """ 
        Return the state of this set of points.
        """
        return self.__state
    state = property(get, set, "Set the state of a set of points")
