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

import Common as common

import logging as log
log.basicConfig(level=log.DEBUG)

class Packet(object) :
    """ 
    A DCC packet -- for documentation of value packet see NMRA standards S9.2.1.
    TODO: insert URL to NNMR
    """

    def __init__(self, packet) :
        """ create a new packet form a list of bytes packet.
        """
        self.packet = packet

    def __repr__(self) :
        s = map(lambda b : "{:02x}".format(b), self.packet)
        return " ".join(s)
                
    def update_checksum(self) :
        """
        calculate and set the checksum of a packet.
        TODO: more pythonish with reduce?
        """
        xor = 0
        for byte in self.packet[:-1] :
            xor^= byte
        self.packet[-1] = xor

# IDLE packet
IDLE = Packet([0xFF, 0x00, 0xFF])
# RESET packet
RESET = Packet([0x00, 0x00, 0x00])

class BA_Packet(Packet) :
    """ A Basic Accessory packet according to NMRA standard S9.2.1
    """
    def __init__(self, address, state = 0) :
        """
        create a basic accessory packet. The address is 11bits
        HHHLLLLLLPP are parsed as followes into a BA paket:  
        - HHH is the 3 bits high address of the accessory
        - LLLLLL is the 6 bits low address of the accessory
        - DD is the 2bits port address within the accessory.
        - state then determins which of two possible gate states is
          activated. 
        As most accessory switch off outputs automatically after an
        approriate on-time, packets genrated are "on" packages only/
        
        @param address 11bits of DCC basic accessory address.
        """
        port = address & 0x3 
        addr_l = (address >> 2) & 0x3F  # 6 bits
        addr_h_not = (~(address >> 8)) & 0x7 # 3 more bits

        Packet.__init__(self, [ (0x80 | addr_l ), (0x88 | port << 1 | (addr_h_not << 4)) , 0])
        self.set_gate(state)

    def get_gate(self) :
        """ return the state of the gate
        """
        return self.packet[1] & 0x1
    def set_gate(self, g) :
        """ set the state of the gate to g
        If g evaluates to True, the gate is set; and reset otherwise.
        """
        self.packet[1] &= ~ (0x1)
        self.packet[1] |= 1 if g else 0
        self.update_checksum()
    state = property(get_gate, set_gate, "Set the state of this accessory.")
    
class Speed128_Packet(Packet) :
    """
    A 128 Speed Step Control instruction packet, see NMRA Standard S9.2.1.
    """
    def __init__(self,
                 address,
                 direction = common.Direction.FORWARDS,
                 speed=0) :
        """
        Creaete a new 128-Speed-Step-Control packet with the given
        (short) loco address, diection and speed.
        """
        log.debug("constr")
        Packet.__init__(self, [address & 0x7F, 0x3F, 0,0])

        if address > 0x7F :
            log.warning("Short DCC address exceeds range: {}".format(address))
        #self.set_speed(speed)
        #self.set_dir(direction)
        self.speed = speed
        self.dir = direction

    def get_speed(self):
        """ return the speed of this packet. Aware of emergance speed
        step.
        """
        log.debug("Speed getter")
        v = self.packet[2] & 0x7F
        if v > 0 : v-= 1
        return v

    def set_speed(self, v):
        """ set speed of this packet. Aware of emergency speed step.
        """
        log.debug("Speed setter")
        if v > 0x7E :
            log.warning("Max speed step exceeded <{}>".format(v))
            v = 0x7F
        elif v > 0 : v += 1
        self.packet[2] &= ~(0x7F)
        self.packet[2] |= v
        self.update_checksum()
    speed = property(get_speed, set_speed, "Set speed of this DCC packet.")

    def get_dir(self):
        """ get direction of this packet."""
        log.debug("Dir Getter")
        d = self.packet[2] & 0x80
        return common.Direction.FORWARDS if d else common.Direction.BACKWARDS

    def set_dir(self, d):
        """ set direction of this packet. """
        log.debug("Dir Setter")
        self.packet[2] &= 0x7f
        self.packet[2] |= 0x80 if d == common.Direction.FORWARDS else 0
        self.update_checksum()
    dir = property(get_dir, set_dir, "Set direction of this DCC packet.")


class FuncOne_Packet(Packet) :
    """
    A Function Group One Instruction packet, see NMRA Standard S9.2.1
    """

    def __init__(self, address) :
        """ create a Function Group One instruction packet for the
        given short address, with F0 on and F1-F4 off.
        """
        Packet.__init__(self, [address & 0x7F, 0x90, 0])
        self.update_checksum()

if __name__== "__main__" :
    print BA_Packet(1, 1)
    print BA_Packet(1, 0)
    print FuncOne_Packet(1)
    m = MF14_Packet(1,0)
    print m
    print m.speed
    m.speed = 16
    print m.speed
    print m

    
    
