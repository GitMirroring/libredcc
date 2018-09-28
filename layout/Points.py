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
    """Abstraction of a layout resource such as points, signals and
    sections of trakc that can be acquired and locked by multiple
    users, eg a bt a route.   
    """

    def __init__(self) :
        """create a lockable resources and initialise its state
        """
        self.owners = set()
        # self.state = None # state should be dealt with in any derived classes

    def __str__(self) :
        return str(self.owners) # + ", " + str(self.state)
        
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
            log.info("{} is already locked by {}".format(self, self.owners))
            return False;

        # no other owner: need to set on the layout:
        self.owners.add(route)
        log.debug("Setting {} to {} on layout".format(self, v))
        return self.set(v) == v

    def unlock(self, owner) :
        """release resouce, ie unlock
        """
        self.owners.discard(owner)


class Points(object, MultiLockable) :
    """Abstraction of a set of points (AKA switch, turnout).
    """

    class State(Enum) : 
        STRAIGHT = 0
        THROWN = 1
        UNKNOWN = -1

    def __init__(self, name, lever, __state=State.UNKNOWN) :

        self.name = name
        self.__state = __state
        self.lever = lever

        MultiLockable.__init__(self)


    def __repr__(self) :
        sb = ["Points(", str(self.name),
              ", ", str(self.__state),
              "| ", MultiLockable.__str__(self),
              ")"]
        return ",".join(sb)
              
    def set(self, state) :
        log.debug("Points setting to state {}".format(state))
        if state == Points.State.STRAIGHT :
            self.lever.state = Lever.State.RELEASED
            self.__state = state
        elif state == Points.State.THROWN :
            self.lever.state = Lever.State.PULLED
            self.__state = state
        else :
            log.warn("Requested unknown state {} for {}.".format(state, self))
        return self.__state
    def get(self) :
        return self.__state
    state = property(get, set, "set points")
                     

class Signal(object) :

    class Aspect(Enum) :
        UNKNOWN = -1
        STOP = 0
        PROCEED = 1

    def sightDistant(aspect) :
        if aspect == Signal.STOP :
            return Speed.SLOW
        elif aspect == Signal.PROCEED :
            return Speed.LINE
        else :
            log.warn("Unreadable aspect {}. Braking.".format(aspect)) :
            return Speed.SLOW

    def sightSignal(aspect) :
        if aspect == Signal.STOP :
            return Speed.STOP
        elif aspect == Signal.PROCEED :
            return Speed.LINE
        else :
            log.warn("Unreadable aspect {}. Emergency stop.".format(aspect) :
            return Speed.EMERCENCY_STOP

    def __init__(self, name, lever, aspect=Aspect.UNKNOWN) :

        self.name = name
        self.lever = lever
        self.__aspect = aspect

        # for locking
        self.owner = None

    def __str__(self) :
        return "Signal " + self.name + ": " + str(self.owner) + ", " + str(self.__aspect)

    def lock(self, route) :
        """
        TODO put this into separate class and make it also take a state
        """
        if self.owner == None or self.owner == route:
            self.owner = route
            return True
        else :
            log.info("{} not held by {}.".format(self, route))
            return False

    def unlock(self, route) :
        if route == self.owner :
            self.owner = None
        else :
            log.info("{} not held by {}.".format(route, self.owner))
            

    def set(self, aspect) :
        if aspect.value == 1 :
            self.lever = Lever.State.PULLED
            self.__aspect = aspect
        else :
            self.lever = Lever.State.RELEASED
            self.__aspect = aspect
            
        log.debug("Setting {} to {}".format(self, aspect))
        
    def stop(self) :
        self.set(Signal.Aspect.STOP)

    
        
