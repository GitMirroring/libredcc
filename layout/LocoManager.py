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

from Common import *
import DCC


from enum import Enum
import itertools as it
import threading
import logging as log
import atexit

class Loco(object) :
    """
    Abstract and hardware indepentent representation of a locomotive.
    """

    def get_speed(self):
        """ Return speed of this loco."""
        return self.lm.get_speed(self)
    
    def set_speed(self, speed):
        """ Set the speed of this loco to speed."""
        self.lm.set_speed(self,speed)
    speed = property(get_speed, set_speed, "Speed of the loco.")

    #def get_dir(self):
    #    return self.lm.get_dir(self)
    #def set_dir(self, dir):
    #    self.lm.set_dir(self,dir)
    #dir = property(get_dir, set_dir, "Direction of the loco.")

    dir = property(lambda this: this.lm.get_dir(this),
                   lambda this, d : this.lm.set_dir(this,d),
                   "Set speed of loco.")

    def __init__(self, name, lm, address) :
        """ Creat a loco with a human readable name, attached to the
        given loco manager lm with the given address. The
        interpretation of the address is up to the given loco manager.

        This should not be called direct -- instead use the
        provideLoco method of the corresponding locomanager.
        """
        # convenience
        self.name = name

        # fixed at construction time
        self.address = address
        # also holds the dynamic data
        self.lm = lm

    def __repr__(self) :
        sb = ["Loco(", self.name, 
              ", addr=" + str(self.address),
              ", speed=" + str(self.speed),
              ", dir=" + str(self.dir)]
        return "".join(sb)

class LocoManager :
    """Abstraction of a loco manager. This is to be extended by more
    concrete implementation. It handles all the locos that are
    controlled by a specifc hardware.
    """

    def __init__(self) :
        """Create a new loco manager.
        """
        self.locos = {}

    def provideLoco(self, name, address) :
        """
        Provide a loco with a given name and address. If a loco with
        the given address does not exist in this locomanager, a new
        one is created. If the address is already used, the loco with
        that address is return and the name of the loco ignored.

        Only this method should be used to create a new loco as it
        ensures that is it registered correctly with the locomanager
        which handles the communication between the loco and hardware.
        """

        #key = (name, address)
        key = address
        if key not in self.locos :
            self.locos[key] = Loco(name, self, address)
        return self.locos[key]

class VirtualLocoManager(LocoManager) :

    def __init__(self) :
        LocoManager.__init__(self)
        self.__speed = {}
        self.__dir = {}

    def get_speed(self, loco) :
        if loco not in self.__speed :
            self.__speed[loco] = 0
        return self.__speed[loco]

    def set_speed(self,loco, v) :
        self.__speed[loco] = v
        log.info("{}: set speed".format(repr(loco)))

    def get_dir(self, loco) :
        if loco not in self.__dir :
            self.__dir[loco] = Direction.FORWARDS
        return self.__dir[loco]

    def set_dir(self, loco, dir) :
        self.__dir[loco] = dir
        log.info("{}: set direction".format(repr(loco)))


class DCC_LocoManager(LocoManager) :
    """
    Interfacing class between a high-level Loco class and the
    underlying DCC protocol.

    This class has an internal worker thread that regularly sends the
    speed and function packets of each registered Loco in this
    LocoManager. The precise way of handling the concurrency are still
    being developed.

    TODO Note:
    The lock is not neccessary if packets are not modified after the
    interal thread has been started up (but they will be -- however
    only throw this LocoManager, or if it is confirmed that dicts can be
    read and new elements inserted concurrently, and/or copyied to
    lists, or iterated over.
    An alternative would to put look direclty on the individual
    packets, which would be a more fine grauned locked at the price of
    locking becoming more complicated -- it is probably not worth this price.

    However without this loco in DCC_LocoManager we would need to set
    locks on the packets individually.
    """

    def __init__(self, cs) :
        """Create a DCC_Locomander that it connected to a DCC Command
        Station cs.
        """
        LocoManager.__init__(self)
        self.packets = {}

        self.cs = cs

        # lock to handle concurrent access to self.packets.
        self.lock = threading.Lock()
    
    def provideLoco(self, name, address) :
        """provide a loco attached to this LocoManager.
        The address is interpretated a short DCC address.
        """
        loco = LocoManager.provideLoco(self, name, address)

        with self.lock:
            if loco not in self.packets :
                self.packets[loco] = (
                    DCC.Speed128_Packet(address),
                    DCC.FuncOne_Packet(address),
                    # other packets, eg FuncGroup2 to be inserted here
                )
        return loco

    def get_dir(self, loco) :
        """ Return directions of given loco.
        """
        with self.lock:
            return self.packets[loco][0].dir

    def set_dir(self, loco, d) :
        """ Set direction of given loco to d
        """
        with self.lock:
            self.packets[loco][0].dir = d

    def get_speed(self, loco) :
        """ Get speed of loco."""
        with self.lock:
            return self.packets[loco][0].speed

    def set_speed(self, loco, v) :
        """ Set speed of loco to v.
        """
        with self.lock:
            self.packets[loco][0].speed = v

    def start(self) :
        """Start internal thread which regularly sends the speed and
        function packets of all registers locos in this LocoManager to
        the command station.
        """
        self.thread = threading.Thread(
            target=self.__run,
            name=str(self.__class__),
        )
        atexit.register(self.stop)
        self.running = True
        self.thread.start()

    def stop(self) :
        """Stop internal thread. Registered locos' packets are not
        longer send to the hardware.
        """
        self.running = False
        self.cs.dev.cancel_write()
        self.cs.dev.cancel_read()
        self.thread.join()
        

    def __run(self) :
        """ Function that sends all packets of all registered locos to
        the command station regularly.

        This is executed by the internal thread while running and not
        be called by users of this class.
        """

        log.info("Thread {} starting.".format(self.thread.name))

        while(self.running) :

            with self.lock :
                packets = self.packets.values()

            for packet in it.chain.from_iterable(packets) :
                self.cs.send(packet)
            self.cs.send(DCC.IDLE)

        log.info("Thread {} ending.".format(self.thread.name))
        
