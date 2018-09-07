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

from Resources import Points, Signal

class AccessoryManager :
    """
    TODO avoid that provideSignal may return an Points and vice-versa
    TODO do we need this intermediate class?
    """
    def __init__(self) :
        self.accessories = dict()

    def providePoints(self, name, address) :
        if address not in self.accessories :
            self.accessories[address] = Points(name, self, address)
        return self.accessories[address]


    def provideSignal(self, name, address) :
        if address not in self.accessories :
            self.accessories[address] = Signal(name, self, address)
        return self.accessories[address]

        
class DCC_AccessoryManager(AccessoryManager) :

    def __init__(self,cs) :
        AccessoryManager.__init__(self)
        self.cs = cs

    def set(self, accessory, state) :
        packet = DCC.BA_Packet()
        if (state == Accessory.State.RELEASED) :

        
    
    
        

