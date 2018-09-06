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

class Loco(object) :

    def get_speed(self):
        return self.lm.get_speed(self)
    def set_speed(self, speed):
        self.lm.set_speed(self,speed)
    speed = property(get_speed, set_speed, "Speed of the loco.")

    def get_dir(self):
        return self.lm.get_dir(self)
    #def set_dir(self, dir):
    #    self.lm.set_dir(self,dir)
    #dir = property(get_dir, set_dir, "Direction of the loco.")

    dir = property(lambda x: lm.get_dir(self),
                   lambda x, d : lm.set_dir(self,d),
                   "Direction of the loco.")



    def __init__(self, name, lm, address,
    ) :

        # convenience
        self.name = name

        # static
        self.address = address
        self.lm = lm # holds the dynamic data

class LocoManager :

    def __init__(self) :
        self.locos = {}

    def provideLoco(name, address) :

        key = (name, address)
        if key not in self.locos :
            locos[key] = Loco(name, address)
        return locos[key]

class DCCLocoManager(LocoManager) :

    def __init__(self, cs) :
        LocoManager.__init__(self)
        self.packets = {}
    
    def provideLoco(name, address) :
        loco = LocoManager.provideLoco(self,name,address)
        if loco not in self.packets :
            packets[Loco] = (
                MF14_Packet(address),
                FuncOne_Packet(address)
                )
        return loco

    def get_dir(self, loco) :
        return locos[loco][0].dir

    def set_dir(self, loco, d) :
        locos[loco][0].dir = d

    def get_speed(self, loco, v) :
        return locos[loco][0].speed

    def set_speed(self, loco, v) :
        locos[loco][0].speed = v

            
            
            
        
        

        



        

        

        
