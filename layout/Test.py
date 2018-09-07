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

from Sprog import Sprog
from LocoManager import DCC_LocoManager
from Accessory import DCC_AccessoryManager
from Points import Points

cs = Sprog("/dev/ttyACM1")
cs.power(True)

lm = DCC_LocoManager(cs)
loco = lm.provideLoco("E3", 1)
lm.provideLoco("Ge4/4", 2)

am = DCC_AccessoryManager(cs)

lever1 = am.provideLever(1)

w1 = Points("W1", lever1)

w1.state = Points.State.THROWN
w1.state = Points.State.STRAIGHT


#lm.running = True
#lm.run()
