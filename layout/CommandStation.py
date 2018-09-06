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

    def __init__(self) :
        #self.queue = Queue() # todo which queue? A Fifo
        self.loco_queue = {}

    def power(self, value) :
        """
        """
        log.debug("Setting power to {}.".format(value))


    def send(self, packet) :
        """
        """
        log.debug("Sending DCC packet <{}>.".format(packet))

    def ba(adddress, state) :
        pass

                      
    def run() :
        """TODO test for termination?
        """
        while True :
            for loco in loco_queue :
                for packet in loco.values() :
                    self.send(packet)
                    
