#ifndef CHIP_H
#define CHIP_H 1

#include "../../../include/avr/avrutil.h"
// \todo how to test that timer 1 does not have 16bit? Well, check whether there is TCNTxH?

/**
   The INT0 pin is the DCCPIN:
 */
#if  defined (__AVR_ATmega328P__) || defined (__AVR_ATmega328__)
#define DCCPORT D
#define PROGPORT DCCPORT

#define DCCPIN PD2
#define PROGPIN PD3

#define IOPORT B

#define IOTIMER 0
#define DCCTIMER 2

#elif defined (__AVR_ATtiny25__) || defined (__AVR_ATtiny45__)
#define DCCPORT B
#define DCCPIN PB2
//#define PROGPORT DCCPORT
//#define PROGPIN PB5
#define HELPERPIN PB3
#undef HELPERLOW
#define IOPORT B

#define IOTIMER 1
#define DCCTIMER 0



#else
#error Pins not yet defined for this AVR chip
#endif

#endif
