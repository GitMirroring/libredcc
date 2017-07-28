#ifndef CHIP_H
#define CHIP_H

#include <avr/avrutil.h>

//! port to use for DCC SIGNAL
#define DCC_PORT B

//! timer for dcc timings
#define DCC_TIMER 0

#ifdef PLAIN
// pin DCC PB3 is selected implicitly -- same as ENABLE_PINS
  #ifdef __AVR_ATmega328P__  
    #ifdef DCC_TIMER != 2
      #error We have to have timer 2 as this toggles PB3 implicitly
      #define ENABLE_PINS _BV(PB3)
    #endif // DCC_TIMER
    #define DCC_PINS 0
    #define DCC_NOT_PINS 0

  #elif __AVR_ATmega32U4__
    #define DCC_PINS _BV(PB7) // IO11
    #define DCC_NOT_PINS 0
    #define ENABLE_PINS 0
    #define ENABLE_NOT_PINS _BV(PB6) // IO10
    #define INT0_PIN PD0
    #define INT0_PORT D
  #else Unknown Chip -- need to define the OCxA pin.
  #endif // _atmeage328p_

#elif defined L620x
#define DCC_PINS _BV(PB2)
#define DCC_NOT_PINS _BV(PB3)
#define ENABLE_PINS _BV(PB0)

#elif defined MOTOR_SHIELD
#define DCC_PINS _BV(PB4)
#define DCC_NOT_PINS _BV(PB5)
#define ENABLE_PINS _BV(PB3)
//#define ENABLE2_PINS _BV(PD3)

#elif defined XDUINO_SHIELD
#define DCC_PINS _BV(PB0)
#define DCC_NOT_PINS _BV(PB3)
#define ENABLE_PINS _BV(PB1)

#else
#error using unknown motor driver
#endif // PLAIN

//! code to toggle dcc pins
#ifdef PLAIN
#define toggle_dcc() // pin is toggled implicitly, nothing to do.
#else
#define toggle_dcc() do { PORTx(DCC_PORT) ^= DCC_PINS | DCC_NOT_PINS; } while(0)
#endif

#define disable_dcc_signal() do {PORTx(DCC_PORT) &= ~ ENABLE_PINS; PORTx(DCC_PORT) |= ENABLE_NOT_PINS;} while(0)
#define enable_dcc_signal()  do {PORTx(DCC_PORT) |= ENABLE_PINS; PORTx(DCC_PORT) &= ~ ENABLE_NOT_PINS;} while(0)

#endif
