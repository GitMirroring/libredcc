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
import DCC

import logging as log

class Lever(object) :
    """Abstraction of a basic accessory that can have only two states.
    In analogy to lever framer, these state are called RELEASED and PULLED
    """

    class State(Enum) : 
        RELEASED = 0
        PULLED = 1
        UNKNOWN = -1

    def __init__(self, am, address, invert = False, state = State.UNKNOWN) :

        self.address = address
        self.am = am
        self.invert = invert
        self.__state = state

    def __repr__(self) :
        sb = ["Lever(am = ", str(self.am),
              ", address = ", repr(self.address),
              ", state=", repr(self.__state),
              ")"]
        return " ".join(sb)

    def set(self, v) :
        log.debug("Lever requested state: {}".format(v))

        if not self.invert :
            _v = v
        else :
            if v == Lever.State.PULLED :
                _v = Lever.State.RELEASED
            elif v == Lever.State.RELEASED :
                _v = Lever.State.PULLED
                
        _v = self.am.set(self, _v)

        if not self.invert :
            self.__state = _v
        else :
            if _v == Lever.State.PULLED :
                self.__state = Lever.State.RELEASED
            elif _v == Lever.State.RELEASED :
                self.__state = Lever.State.PULLED
        return self.__state

    def get(self) :
        return self.__state
    state = property(get, set, None, "Set the state of this accessory.")


class AccessoryManager :
    """
    """
    def __init__(self) :
        self.accessories = dict()

    def provideLever(self, address, invert=False) :
        if address not in self.accessories :
            self.accessories[address] = Lever(self, address, invert)
        else :
            log.info("Request of existing accessory: {}".format(self.accessories[address]))
        return self.accessories[address]

    def set(self, accessory, state) :
        log.info("Virtual: Setting {} to {}.".format(accessory, state))
        return state


class DCC_AccessoryManager(AccessoryManager) :

    def __init__(self,cs) :
        AccessoryManager.__init__(self)
        self.cs = cs

    def set(self, accessory, state) :

        log.debug("Requested state: {}".format(state))

        if (state != Lever.State.RELEASED) and (state != Lever.State.PULLED) :
            log.warn("Requesting unhandled state {} for {}".format(state, accessory))
            return Lever.State.UNKNOWN
        # FIXME: work-around for different behaviour of 2.7.12 and 2.7.13 to deal with enums:
        # 12 seems to have .value, but 13 not. 13 converts automatically to integer, and 12 not.
        # or perhaps it is different version of the enum package in these two installations.

        #packet = DCC.BA_Packet(accessory.address, state.value) # works for 2.7.12, but not 2.7.13
        packet = DCC.BA_Packet(accessory.address, 1 if state == Lever.State.PULLED else 0) # works for both

        self.cs.send(packet)
        self.cs.send(DCC.IDLE)
        self.cs.send(packet)

        return state


        
    
    
        

