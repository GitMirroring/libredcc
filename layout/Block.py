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

import logging as log

class Block :
    """Abstraction of a block: A block is a section of track that can one and only one train. 
    """

    class State(Enum) :
        """ States the block can be in:
        """
        FREE = 0 # not reserved for a train, and not occupied either
        RESERVED = 1 # reserved for a train
        OCCUPIED = 2 # occuppied by a train

    def __init__(self,
                 name, 
                 downSensor = None,
                 upSensor = None,
                 downSignal = None,
                 upSignal = None) :
        """
        Each block has an orientation given by its down and its up end
        (metapher of British practice of milage count). It
        may have signals at its up and down end. 
        For automatic working, it needs to have a point sensor at its
        up and down ends -- the sensor can in fact be the same for up
        and down end and in that case shoud sit in the middle
        of the block -- so that a train stopping at the sensor does
        not foul another block.
        """

        # for human convenience
        self.name = name

        # properties fixed at creation
        self.downSensor = downSensor
        self.upSensor = upSensor
        self.downSignal = downSignal
        self.upSignal = upSignal

        # dynamic properties
        self.train = None;
        self.state = Block.State.FREE

    def __str__(self) :
        return "Block( " + self.name + ": " + str(self.state) + ", " + str(self.train) + ")"
            
    def lock(self, train, v) :
        """
        acquire the block in a certain state for interlocking
        """
        if self.train is not None :
            log.info("{} held by {}".format(self, self.train))
            return False
        elif v != self.state :
            log.info("{} is not in requested state {}".format(self, v))
            return False
        else :
            self.train = train
            log.debug("{} locked for {}".format(self, train))
            return True

    def unlock(self, train) :
        """ Undo a previous locking of this block
        """
        if self.train == train :
            self.train = None
            return True
        else :
            log.info("{} can't be unlocked by {}".format(self, train))
            return False

    def reserve(self, train) :
        """
        Reserve the block as destination for train.
        """
        if self.train is not None:
            log.info("{} held by {}".format(self, self.train))
            return False
        elif self.state != Block.State.FREE :
            log.info("{} is not free.".format(self))
            return False
        else :
            self.train = train
            self.state = Block.State.RESERVED 
            return True

    def onEntering() :
        log.info("Train {} is entering {}".format(self.train, self))
        if self.state != Block.State.RESERVED :
            log.warn("{}: Unexpted train entering.".format(self))
        self.state == Block.State.OCCUPIED
        # notify train of entering? eg to look at signal and reduce speed?


    def onExit() :
        log.info("Train {} has left {}.".format(self.train, self))
        if self.state != Block.State.OCCUPIED :
            log.warn("{}: Unexpted exit.".format(self))
        self.train = None
        self.state = Block.State.FREE
        # notify train?

    def onEntered() :
        log.info("{}: Train is in.".format(self))
        if self.state != Block.State.RESERVED :
            log.warn("{}: Unexpected train entered.".format(self))
        # notify train? to look at signal and stop?
