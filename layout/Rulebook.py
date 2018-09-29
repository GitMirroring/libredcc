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



"""
Rulebook
"""

from Signal import Signal
from Common import Speed

import logging as log


class Rulebook(object):

    signalledSpeeds = {
        Signal.Aspect.STOP    : ( Speed.SLOW, Speed.STOP ),
        Signal.Aspect.PROCEED : ( Speed.LINE, Speed.LINE ),
    }

    @staticmethod
    def distantSpeedSignalled(aspect) :
        """Return the speed that corresponds to a signal aspect seen
        at a distant (or when the correpsind distant signal aspect is sighted)
        Static function that converts signal aspects to speeds when
        the signal aspect is sighted at a distance (eg upon passing
        the distant signal, or just seeing the main signal in the
        distance.  
        """
        if aspect not in Rulebook.signalledSpeeds :
            log.warn("Distant {} not in rule book -- proceeding slowly".format(aspect))
            return Speed.SLOW
        else :
            return signalledSpeeds[aspect][0]

    @staticmethod
    def speedSignalled(aspect) :
        """Return the speed that corresponds to a signal aspect seen
        when near the signal.
        Static function that converts signal aspects to speeds when
        the signal aspect is sighted at a distance (eg upon passing
        the distant signal, or just seeing the main signal in the
        distance.  
        """
        if aspect not in Rulebook.signalledSpeeds :
            log.warn("{} not in rule book -- stopping".format(aspect))
            return Speed.STOP
        else : return signalledSpeeds[aspect][1]
        

