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
    In analogy to lever in a signal box frame, theses state are called RELEASED and PULLED. 
    """

    class State(Enum) :
        """
        Possible states of a lever.
        """
        RELEASED = 0
        PULLED = 1
        UNKNOWN = -1

        @staticmethod
        def invert(do_it, state) :
            """If inv is true, swap states PULLED and RELEASED,
               otherwise just return the state. 
            """
            if not do_it : return state
            elif state == Lever.State.RELEASED : return Lever.State.PULLED
            elif state == Lever.State.PULLED : return Lever.State.RELEASED
            else : return state

    def __init__(self, am, address, invert = False, state = State.UNKNOWN) :
        """Create a new lever connected to AccessoryManager am. Invert
        determins whether the meanings of PULLED and RELEASED are
        inverted for this lever, and state sets the initial state.
        """

        # fixed at creation
        self.address = address
        self.am = am
        self.invert = invert

        # dynamic data
        self.__state = state

    def __repr__(self) :
        sb = ["Lever(am = ", str(self.am),
              ", address = ", repr(self.address),
              ", state=", repr(self.__state),
              ")"]
        return " ".join(sb)

    def set(self, v) :
        """
        Set lever to state v on the layout. This function takes
        self.invert into account.
        """
        log.debug("Lever requested state: {}".format(v))

        _v = Lever.State.invert(self.invert, v)
        _v = self.am.set(self, _v)
        self.__state = Lever.State.invert(self.invert,_v)

        return self.__state

    def get(self) :
        """Return the state of this lever possibly taking inversion of
        the lever into account.
        """
        return self.__state
    state = property(get, set, None, "Set the state of this lever.")

class AccessoryManager :
    """
    Abstraction of an accessory manager.
    TODO Not sure whether this intermediate layer of apsraction is
    neede between levers and the low-level hardware commands?
    """
    def __init__(self) :
        self.accessories = dict()

    def __repr__(self) :
        return "AccessoryManager()"

    def provideLever(self, address, invert=False) :
        """Provide a lever with the given address from this
        AccessoryManager.
        If a lever with this address exists in the accessory manager,
        it is returned. If not is is created. Invert specifices
        whether the lever as an inverted logic wrt to the layout commands.
        """
        if address not in self.accessories :
            self.accessories[address] = Lever(self, address, invert)
        else :
            log.info("Request of existing accessory: {}".format(self.accessories[address]))
        return self.accessories[address]

    def set(self, accessory, state) :
        """Set accessory on this AccessoryManager to the given state.
        """
        log.info("Virtual: Setting {} to {}.".format(accessory, state))
        return state

class DCC_AccessoryManager(AccessoryManager) :
    """An accessory manager that connects to a DCC CommandStation.
    """

    def __init__(self, cs) :
        """Create a new accessory manager connected to command station cs."""
        AccessoryManager.__init__(self)
        self.cs = cs

    def __repr__(self) :
        return "DCC_AccessortManager(cs={})".format(self.cs)

    def provideLever(self, address, invert=False) :
        """
        provide a lever from this manager and check whether DCC
        address is in range

        TODO: better way to check and convert to integer?
        """

        try :
            _address = int(str(address), 0)
        except :
            # couldn't convert address to an integer
            _address = -1

        if _address < 0 or _address > ( (1<<12) - 1) :
            log.warn("<{}> is not a valid 11-bit DCC Basic Accessory address.".format(address))
            return None
        
        return AccessoryManager.provideLever(self,_address, invert)


    def set(self, lever, state) :
        """Set the state of a lever on the layout.
        """

        log.debug("Requested state: {}".format(state))

        if (state != Lever.State.RELEASED) and (state != Lever.State.PULLED) :
            log.warn("Requesting unhandled state {} for {}".format(state, lever))
            return Lever.State.UNKNOWN
        # FIXME: work-around for different behaviour of Python 2.7.12
        # and 2.7.13 to deal with enums:
        # 12 seems to have .value, but 13 not. 13 converts automatically to integer, and 12 not.
        # or perhaps it is a different version of the enum package in these two installations?

        #packet = DCC.BA_Packet(lever.address, state.value) # works
        #for 2.7.12, but not 2.7.13.
        # works for both:
        packet = DCC.BA_Packet(lever.address, 1 if state == Lever.State.PULLED else 0) 

        # send each packet twice:
        self.cs.send(packet)
        self.cs.send(DCC.IDLE)
        self.cs.send(packet)

        return state

