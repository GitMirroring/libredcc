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
import itertools as it
import threading
import logging as log

import DCC

class Loco(object) :

    def get_speed(self):
        return self.lm.get_speed(self)
    def set_speed(self, speed):
        self.lm.set_speed(self,speed)
    speed = property(get_speed, set_speed, "Speed of the loco.")

    #def get_dir(self):
    #    return self.lm.get_dir(self)
    #def set_dir(self, dir):
    #    self.lm.set_dir(self,dir)
    #dir = property(get_dir, set_dir, "Direction of the loco.")

    dir = property(lambda this: this.lm.get_dir(this),
                   lambda this, d : this.lm.set_dir(this,d))



    def __init__(self, name, lm, address) :

        # convenience
        self.name = name

        # static
        self.address = address
        self.lm = lm # holds the dynamic data

class LocoManager :

    def __init__(self) :
        self.locos = {}

    def provideLoco(self, name, address) :

        #key = (name, address)
        key = address
        if key not in self.locos :
            self.locos[key] = Loco(name, self, address)
        return self.locos[key]

class DCC_LocoManager(LocoManager) :
    """
    The lock is not neccessary if packets is not modified after the
    thread has been started up or if it is confirmed that dicts can be
    read and new elements inserted concurrently.  

    However without this loco in DCC_LocoManager we would need to set
    locks on the packets individually.
    """

    def __init__(self, cs) :
        LocoManager.__init__(self)
        self.packets = {}

        self.cs = cs

        self.lock = threading.Lock()
    
    def provideLoco(self, name, address) :
        loco = LocoManager.provideLoco(self,name,address)

        with self.lock:
            if loco not in self.packets :
                self.packets[loco] = (
                    DCC.MF14_Packet(address),
                    DCC.FuncOne_Packet(address)
                )
        return loco

    def get_dir(self, loco) :
        with self.lock:
            return self.packets[loco][0].dir

    def set_dir(self, loco, d) :
        with self.lock:
            self.packets[loco][0].dir = d

    def get_speed(self, loco) :
        with self.lock:
            return self.packets[loco][0].speed

    def set_speed(self, loco, v) :
        with self.lock:
            self.packets[loco][0].speed = v

    def start(self) :
        self.thread = threading.Thread(target=self.run,
                             name=str(self.__class__),
        )
        self.running = True
        self.thread.start()

    def stop(self) :
        self.running = False
        self.dev.cancel_write()
        self.dev.cancel_read()
        self.thread.join()
        

    def run(self) :

        log.info("Thread {} starting.".format(self.thread.name))

        while(self.running) :

            with self.lock :
                packets = self.packets.values()

            for packet in it.chain.from_iterable(packets) :
                self.cs.send(packet)
            self.cs.send(DCC.IDLE)

        log.info("Thread {} ending.".format(self.thread.name))
        
