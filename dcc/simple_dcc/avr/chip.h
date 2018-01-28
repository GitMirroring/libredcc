/* 
 * Copyright 2017 André Grüning <libredcc@email.de>
 *
 * This file is part of LibreDCC.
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
 */

#ifndef CHIP_H
#define CHIP_H

#include <avr/avrutil.h>

//! port to use for DCC SIGNAL
#define DCC_PORT B

//! timer for dcc timings
#define DCC_TIMER 2

//! timer for ir reciever:
#define IR_TIMER 0

#ifdef PLAIN
// pin DCC PB3 is selected implicitly -- same as ENABLE_PINS
  #ifdef __AVR_ATmega328P__  
    #if DCC_TIMER != 2
      #error We have to have timer 2 as this toggles PB3 implicitly
    #endif // DCC_TIMER
#define ENABLE_PINS _BV(PB3) 
    #define ENABLE_NOT_PINS  _BV(PB1)
    #define DCC_PINS 0
    #define DCC_NOT_PINS 0
    #define FAULT_NOT_PINS _BV(PD2)
    #define FAULT_PORT D

  #elif __AVR_ATmega32U4__
    #if DCC_TIMER != 0
      #error We have to have timer 0 as this toggles PB7 implicitly
    #endif
    #define DCC_PINS _BV(PB7) // IO11
    #define DCC_NOT_PINS 0
    #define ENABLE_PINS 0
    #define ENABLE_NOT_PINS _BV(PB6) // IO10
    #define FAULT_NOT_PINS _BV(PD0)
    #define FAULT_PINS 0
    #define FAULT_PORT D
  #else
  #warning Unknown Chip -- need to define the OCxA pin.
  #endif // _atmega328p_

#elif defined L620x
#define DCC_PINS _BV(PB2)
#define DCC_NOT_PINS _BV(PB3)
#define ENABLE_PINS _BV(PB0)

#elif defined MOTOR_SHIELD
#define DCC_PINS _BV(PB4)
#define DCC_NOT_PINS _BV(PB5)
#define ENABLE_PINS _BV(PB3)
#define ENABLE_NOT_PINS 0
//#define ENABLE2_PINS _BV(PD3)

#elif defined XDUINO_SHIELD
#define DCC_PINS _BV(PB0)
#define DCC_NOT_PINS _BV(PB3)
#define ENABLE_PINS _BV(PB1)

#else
#error using unknown motor driver
#endif // PLAIN

#ifndef FAULT_PINS
#warning No fault ins defined, so we are using none.
#define FAULT_PINS 0
#endif

//! code to toggle dcc pins
#ifdef PLAIN
#define toggle_dcc() // pin is toggled implicitly, nothing to do.
#else
#define toggle_dcc() do { PORTx(DCC_PORT) ^= DCC_PINS | DCC_NOT_PINS; } while(0)
#endif

#define disable_dcc_signal() do {PORTx(DCC_PORT) &= ~ ENABLE_PINS; PORTx(DCC_PORT) |= ENABLE_NOT_PINS;} while(0)
#define enable_dcc_signal()  do {PORTx(DCC_PORT) |= ENABLE_PINS; PORTx(DCC_PORT) &= ~ ENABLE_NOT_PINS;} while(0)

#endif
