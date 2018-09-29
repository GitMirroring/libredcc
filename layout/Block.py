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
from Common import *
from Train import Train

import logging as log

class Block :
    """Abstraction of a block: A block is a section of track that can
    hold one and only one train (at least in first approximation, eg
    excluding permissive working or entering an occupied block under
    caution).
    """
    class State(Enum) :
        """ States the block can be in.
        """
        FREE = 0 # not reserved for a train, and not occupied either
        RESERVED = 1 # reserved for a train
        OCCUPIED = 2 # occuppied by a train

    def __init__(self,
                 name, 
                 downSensor,
                 upSensor,
                 downSignal,
                 upSignal) :
        """
        A strech of treck that can only be occupid by one and only one
        train.
        For automation purpuse, each block needs to have
        - signals at both ends -- these can be virtual
        - point sensors at both ends

        Each block has an orientation given by its down and its up
        end: The direction from down to up we define as Common.FORWARDS.
        (British way of designating directions of railway lines). 

        For automatic working, it needs to have a point sensor at its
        up and down ends -- the sensor can in fact be the same for the
        and down ends, and in that case should sit in the middle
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

        # dynamic properties:
        self.train = None;
        self.state = Block.State.FREE

        # direction the block is being used in
        self.direction = Direction.UNKNOWN 
        
    def __repr__(self) :
        sb = [ "Block(",  self.name , ", ",
               str(self.state), ", ",
               str(self.train), ", ",
               str(self.direction), ")"]
        return "".join(sb)

    def __str__(self) :
        return "Block({})".format(self.name)
            
    def lock(self, train, v) :
        """
        Reserve the block for train in state v.
        This successed if the block is in the requested state and does
        not have a train allocated.

        TODO this is probably not required -- delete?
        Probalby only needed if we cross a block in the course of a
        route a need to make sure it is not allocated to another train.
        """
        if self.train is not None :
            log.info("{} held by other train.".format(self))
            return False
        elif v != self.state :
            log.info("{} is not in requested state {}".format(self, v))
            return False
        else :
            self.train = train
            log.debug("{} locked.".format(self, train))
            return True

    def unlock(self, train) :
        """ Undo a previous locking of this block
        TODO: needed? 
        """
        if self.train == train :
            self.train = None
            return True
        else :
            log.info("{} can't be unlocked by {}".format(self, train))
            return False

    def reserve(self, train, direction = Direction.FORWARDS) :
        """
        Reserve the block as destination for train.
        To succeed the block must be FREE at the time of calling and
        not being held by another train.
        """
        if self.train is not None:
            log.info("{} held by other train.".format(self))
            return False
        elif self.state != Block.State.FREE :
            log.info("{} not free.".format(self))
            return False
        else :
            self.train = train
            self.state = Block.State.RESERVED
            self.direction = direction
            return True

    def unreserve(self, train) :
        """
        Unreserve a previously reserved block.
        """
        if train == self.train and self.state == Block.State.RESERVED :
            log.info("{}: unreserving.".format(self))
            self.train = None
            self.state = Block.State.FREE
            self.direction = Direction.UNKNOWN
            return True
        elif self.state == Block.State.OCCUPIED :
            log.info("{} is occupied".format(self))
        else :
            log.info("{} has not be reserved for {}.".format(self, train))
        return False

    # def nxSensorHandler(sensor, state) :

    #     if sensor != Sensor.State.ACTIVE :
    #         log.debug("{}: ignoring {} from {}.".format(self,state,sensor))
    #     elif self.state == Block.State.RESERVED :
    #         self.onEntring(sensor, state)
    #     elif self.state == Block.State.OCCUPIED :
    #         self.onEntered(sensor, state)
    #     else :
    #         log.warn("{}: Suprious active event from {}.".format(self,sensor))

    # def handleEntering(sensor, state) :
        
    #     # 1. Block is in reserved state and we have a sensor active event.
            
    #     # logical xor:
    #     if (sensor is self.upSensor) != (self.direction is Direction.BACKWARDS) :
    #         # we have a train entering
    #         pass
    #     else :
    #         log.warn("{}: train entering from wrong end.")
    #     self.onEntering()

    # def handleEntered(sensor, state) :

    #     # 1. Block is in occupied state and we have a sensor active event.
    #     if (sensor is self.downSensor) != (self.direction is Direction.BACKWARDS) :
    #         # we have a train entered
    #         pass
    #     else :
    #         log.warn("{}: train has entered from wrong end.")
    #     self.onEntered()
  
    def onTrainEntering(self) :
        """Function triggers other actions that happens when a train
        enters this block. A route registers this function with the
        entry sensor for the corresponding direction.
        """
        log.info("{}: train entering.".format(self)) # 
        if self.state != Block.State.RESERVED :
            log.warn("{}: Unexpected train entering.".format(self))
        self.state = Block.State.OCCUPIED
        self.train.entering(self)

    def onTrainEntered(self) :
        log.info("{}: Train is in.".format(self))
        if self.state != Block.State.OCCUPIED :
            log.warn("{}: train entered unexpectedly.".format(self))
        # notify train? to look at signal and stop?
        self.train.entered(self)

    def onTrainStarting(self) :
        """Do we need this event?
        """
        pass

    def onTrainLeaving(self) :
        log.info("{}: Train leaving.".format(self))
        if self.state != Block.State.OCCUPIED :
            log.warn("{}: train leaving unexpectedly.".format(self))
        self.upSignal.stop()
        #startingSignal = self.signal[self.direction]
        #self.train.leaving(self)

    def onTrainLeft(self) :
        log.info("Train {} has left {}.".format(self.train, self))
        if self.state != Block.State.OCCUPIED :
            log.warn("{}: Unexpected exit.".format(self))
        self.train = None
        self.state = Block.State.FREE
        self.direction = Direction.UNKNOWN
        # notify train?
        #self.train.left(self) 

