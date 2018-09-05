#!/usr/bin/python
# -*- coding: latin-1 -*-

from AccessoryManager import AccessorManager

from enum import Enum
#from queue import Queue

import serial

import logging as log
log.basicConfig(level=log.DEBUG)


class CommandStation() :

    def __init__(self) :
        #self.queue = Queue() # todo which queue? A Fifo
        self.loco_queue = {}

    def power(self, value) :
        """
        """
        log.debug("Setting power to {}.".format(value))


    def send(self, packet) :
        """
        TODO: not sure whether it is good to have this in this interface
        """
        log.debug("Sending DCC packet <{}>.".format(packet))

                      
    def run() :
        """TODO test for termination?
        """
        while True :
            for loco in loco_queue :
                for packet in loco.values() :
                    self.send(packet)

    
    
        
        
        

        
        





