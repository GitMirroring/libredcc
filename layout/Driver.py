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
