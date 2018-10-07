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
log.basicConfig(level=log.DEBUG)

class CommandStation() :
    """
    Abstraction of a command station.
    """

    def __init__(self) :
        pass

    def power(self, value) :
        """
        switch the power state to value -- typically power can just be on and off.
        """
        log.debug("Setting power to {}.".format(value))


    def send(self, packet) :
        """
        send a packet to the hardware.
        """
        # log.debug("Sending DCC packet <{}>.".format(packet))
