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

import logging

class MultiLockable(object) :
    """Abstraction of a layout resource such as points, signals and
    sections of trakc that can be acquired and locked by multiple
    users, eg a bt a route.   
    """

    def __init__(self) :
        """create a lockable resources and initialise its state
        """
        self.owners = set()
        self.state = None

    def __str__(self) :
        return str(self.owners) + ", " + str(self.state)
        
    def lock(self, route, v) :
        """lock this resourse in state v
        @return false if unsucessful
        """

        # if as desired, just add acquirer to the list of owners:
        if self.state == v :
            self.owners.add(route)
            return True;

        # if other owners, nothing we can do:
        if len(self.owners) != 0 :
            logging.info("{} is already locked by {}".format(self, self.owners))
            return False;

        # no other owner: need to set on the layout:
        self.owners.add(route)
        logger.debug("Setting {} to {} on layout".format(self, v))
        return self.set(v) == v

    def unlock(self, owner) :
        """release resouce, ie unlock
        """
        self.owners.discard(owner)

class Points(MultiLockable) :
    """Abstraction of a set of points (AKA switch, turnout).
    """

    class State(Enum) : 
        STRAIGHT = 0
        THROWN = 1
        UNKNOWN = 2

    def __init__(self, name, am, address) :
        MultiLockable.__init__(self)

        self.name = name
        self.address = address
        self.am = am
        self.state = Points.State.UNKNOWN

    def __str__(self) :
        return "Points " + str(self.name) + ": " + str(self.address) + ", " + str(self.state) + "| " + MultiLockable.__str__(self)

    def set(self, v) :
        self.state = am.set(self, v)
        return self.state

class Signal :

    class Aspect(Enum) :
        UNKNOWN = -1
        STOP = 0
        PROCEED = 1

        # for DB signals:
        HP0 = STOP 
        HP1 = PROCEED

    def __init__(self, name, am, address) :

        # convenience
        self.name = name


        
        # static data
        self.am = am
        self.address = address

        # dynamic data
        self.owner = None
        self.aspect = Signal.Aspect.UNKNOWN

    def __str__(self) :
        return "Signal " + self.name + ": " + str(self.owner) + ", " + str(self.aspect)

    def lock(self, route) :

        if self.owner == None or self.owner == route:
            self.owner = route
            return True
        else :
            logging.info("{} not held by {}.".format(self, route)
            return False

    def unlock(self, route) :
        if route == self.owner :
            self.owner = None
        else :
            logging.info("{} not held by {}.".format(route, self.owner))
            

    def set(self, aspect) :
        if self.aspect == aspect :
            return True
        else :
            logging.debug("Setting {} to {}".format(self, aspect)
            cs.ba(address, 1 if aspect == Signal.Aspect.PROCEED else 0)
            self.aspect = aspect

    def stop(self) :
        self.set(Signal.Aspect.STOP)

    
        
