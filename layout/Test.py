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

log.basicConfig(level=log.DEBUG, filename="layout.log")
console = log.StreamHandler()
console.setLevel(log.INFO)
log.getLogger('').addHandler(console)

log.warn("Warn message")

from Sprog import Sprog
from LocoManager import DCC_LocoManager
from Accessory import DCC_AccessoryManager 
from Points import Points
from CommandStation import CommandStation
import Common


cs = Sprog("/dev/ttyACM0")
#cs = CommandStation()

lm = DCC_LocoManager(cs)


e3 = lm.provideLoco("E3", 3)
diesel = lm.provideLoco("Diesel", 4)
stainz = lm.provideLoco("Stainz", 5)


am = DCC_AccessoryManager(cs)

lever7 = am.provideLever(7)
lever9 = am.provideLever(9)
lever10 = am.provideLever(10)
lever11 = am.provideLever(11,invert=True)

#print "State is {}".format(int(Points.State.STRAIGHT))

w1 = Points("W1", lever9)
w2 = Points("W2", lever11)



cs.power(True)

w1.state = Points.State.THROWN
w2.state = Points.State.STRAIGHT




#lm.running = Truexs
#lm.run()
