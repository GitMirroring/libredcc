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

from CommandStation import CommandStation
import DCC
import serial
import threading

import logging as log
log.basicConfig(level=log.DEBUG)

class Sprog(CommandStation) :
    """
    A command station based on the Sprog hardware.
    See <URL>.
    TODO: add URL of Sprog hardware and commands
    """

    def __init__(self, device_name) :
        """ Create a new Sprog command station with sprog connected on
        the (virtual) serial port device_name.
        """
        CommandStation.__init__(self)
        #AccessoryManager.__init__(self)

        self.dev = serial.Serial(device_name,
                                  9600,
                                timeout = 10
                                )

        # Read welcome message and remove any garbage
        # welcome = self.dev.read_until('\r')
        # logging.info("Sprog Welcome: <{}>".format(welcome))
        self.dev.write("\r")
        self.await_prompt()
        if self.dev.in_waiting:
            garbage = self.dev.readall()
            log.warn("Collecting garbage input: <{}>".format(garbage))

        self.lock = threading.Lock()

    def await_prompt(self) :
        """
        Block (with timeout) on the serial port until we get a valid prompt.
        TODO check for error messages!
        """
        # prompt ends in '> \r'
        prompt = self.dev.read_until('> ')
        #log.debug("Prompt: <{}>".format(prompt))

        # did we time out? or get the correct prompt?
        if prompt[-2:] != '> ' :
            log.warn("Unexpeced prompt: <{}>".format(prompt.strip()))
            if self.dev.in_waiting:
                garbage = self.dev.readall()
                log.warn("Collecting garbage input: <{}>".format(garbage.strip()))
            return False
        

        # prompt should have either R or P at third last position:
        if (prompt[-3] != 'P') and (prompt[-3] != 'R') :
            log.warn("Unexpected status letter in prompt: <{}>".format(prompt[-3]))
            if self.dev.in_waiting :
                garbage = self.dev.readall()
                log.warn("Collecting garbage input: <{}>".format(garbage.strip()))
            return False
        
        return True


    def send(self, packet) :
        """
        Send a DCC packet to the hardware.
        Note: This function locks on this Commandstation so that
        concurrent accesses to the port through send are handled
        correctly.

        @todo would be more efficient to always first wait on a prompt
        and then send the new packet.
        """
        CommandStation.send(self, packet)

        s = "O " + str(packet) + "\r"
        # log.debug("Packet to send: {}".format(s))

        with self.lock :
            self.dev.write(s)
            ok = self.await_prompt()

        return ok

    def power(self, value) :
        """
        Switch power. If value evaluated to True, power is switched
        on; and off otherwise.

        Locks on this command station to allow concurrent use of
        functions power and send.
        """

        CommandStation.power(self,value)

        # switch power
        cmd = "+\r" if value else "-\r"

        with self.lock:
            self.dev.write(cmd)
            ok = self.await_prompt()
        return ok

if __name__== "__main__" :
    cs = Sprog("/dev/ttyACM0")
        
