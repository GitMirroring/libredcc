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

import Common

from Sprog import Sprog
from LocoManager import VirtualLocoManager, DCC_LocoManager
from Accessory import AccessoryManager, DCC_AccessoryManager
from SensorManager import SensorManager, Hsi88SensorManager
from Points import Points
from Signal import Signal
from CommandStation import CommandStation
from Train import Train
from Driver import Driver, AutoDriver

from Block import Block
from Route import Route

cs = Sprog("/dev/ttyACM0")
#lm = DCC_LocoManager(cs)
am = DCC_AccessoryManager(cs)
sm = Hsi88SensorManager("/dev/ttyACM1")
#am = DCC_AccessoryManager(cs)
#sm = Hsi88SensorManager("/dev/ttyACM1")

#cs.power(True)
#lm.start()
#sm.start()

vlm = VirtualLocoManager()
vam = AccessoryManager()
vsm = SensorManager()

cs.power(True)
#lm.start()

lm = vlm
#am = vam
#sm = vsm

e3 = lm.provideLoco("E3", 3)
diesel = lm.provideLoco("Diesel", 4)
stainz = lm.provideLoco("Stainz", 5)

lever7 = am.provideLever(7)
lever9 = am.provideLever(9)
lever10 = am.provideLever(10)
lever11 = am.provideLever(11,invert=True)

w1 = Points("W1", lever9)
w2 = Points("W2", lever11)

A = Signal("A", lever7)
F = Signal("F", lever10)

N1 = Signal("N1")
N2 = Signal("N2")

P1 = Signal("P1")
P2 = Signal("P2")

LeftEnd = Signal("Left Buffer Stop")
RightEnd = Signal("Right Buffer Stop")

w1.state = Points.State.STRAIGHT # Why six time on log?
w2.state = Points.State.STRAIGHT

left = Block(
    name="Left",
    downSensor = sm.provideSensor(1),
    upSensor = sm.provideSensor(2),
    upSignal = A,
    downSignal = LeftEnd
)

main = Block(
    name="Main",
    downSensor = sm.provideSensor(3),
    upSensor = sm.provideSensor(4),
    upSignal = N1,
    downSignal = P1
 )

loop = Block(
    name="Loop",
    downSensor = sm.provideSensor(5),
    upSensor = sm.provideSensor(6),
    upSignal = N2,
    downSignal = P2
 )

right = Block(
    name="Right",
    downSensor = sm.provideSensor(7),
    upSensor = sm.provideSensor(8),
    upSignal = RightEnd,
    downSignal = F,
)

left2main = Route(
    name = "left2main",
    down = left,
    up = main,
    interlocking = { w1 : Points.State.STRAIGHT }
)

left2loop = Route(
    name = "left2loop",
    down = left,
    up = loop,
    interlocking = { w1 : Points.State.THROWN }
)

main2right = Route(
    name = "main2right",
    down = main,
    up = right,
    interlocking = {w2 : Points.State.STRAIGHT }
)

loop2right = Route(
    name = "loop2right",
    down = loop,
    up = right,
    interlocking = {w2: Points.State.THROWN }
)

#left2main.set("Zug1")
#left2loop.set("Zug2")
#main2right.set("Zug3")
#left2main.release("Zug1")
#left2main.set("Zug4")


driver1 = AutoDriver("driver1", stainz)
driver2 = AutoDriver("driver2", e3)


zug1 = Train("Zug1")
zug2 = Train("Zug2")

zug1.addDriver(driver1)
zug2.addDriver(driver2)

left.reserve(zug1)

left2main.set()
s3 = sm.provideSensor(3)
s4 = sm.provideSensor(4)

import Sensor
s3.update(Sensor.Sensor.State.ACTIVE)
s4.update(Sensor.Sensor.State.ACTIVE)

left.reserve(zug2)
left2loop.set()

s5 = sm.provideSensor(5)
s6 = sm.provideSensor(6)

s5.update(Sensor.Sensor.State.ACTIVE)
s6.update(Sensor.Sensor.State.ACTIVE)

loop2right.set()

s7 = sm.provideSensor(7)
s8 = sm.provideSensor(8)

s7.update(Sensor.Sensor.State.ACTIVE)
s8.update(Sensor.Sensor.State.ACTIVE)


