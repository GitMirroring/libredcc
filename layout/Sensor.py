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

class Sensor :
    """ Abstraction of a Layout Sensor -- ie any feedback device that
    returns information from the layout.
    """

    class State(Enum) :
        INACTIVE = 0
        ACTIVE = 1

    def __init__(self, address) :
        """Create a new sensor with given hardware address.
        """

        # static variables
        self.observers = set()
        self.address = address
        self.oneTimeObservers = set()
        # self.lock = threading.lock()

        # TODO register with sensor manager?

    def __str__(self) :
        return "Sensor " + str(self.address)
        
    def register(self, method) :
        """Register a (bound) method with one free parameter to
        receive updates of this sensor.
        """
        self.observers.add(method)

    def executeOnce(self, method) :
        """Register a (bound) method with one free parameter to
        recieve updates of this sensor. A registered method is
        executed and unregistered if its condition(value) evaluates to True.
        """
        self.oneTimeObservers.append(method)

    def discardOnce(self, method) :

        self.oneTimeObservers.discard(method)
        
        

    def update(self, value) :
        """1. Notify all registered observers of a new value of this
        Sensor. The registered methods are called as method(value).
        2. Notify all one time obsevers is their condition is met.
        The condition is called as condition(value). If this evaluates
        to true, their method is executed as method(), and
        subsequently removed from oneTimeObservers.
        """

        logging.debug("{} updated to {}".format(self, value))
        
        for o in self.observers: o(value)

        if value == Sensor.State.ACTIVE :
            # avoid race condition in case one of the oneTimeObservers adds
            # a oneTimeObserver to this Sensor. 
            due = list(self.oneTimeObservers)
            self.oneTimeObservers = ()

            for o in due : o()
            
            
        

        




                                   
            

        
