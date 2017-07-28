/* 
 * Copyright 2017 André Grüning <libredcc@email.de>
 *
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
 */

/** @file This file contains usuful definitions for work with various AVR chips.
 */

#ifndef AVRUTIL
#define AVRUTIL 1

#include <avr/io.h>


//! helper macros to concat 3 string to a new symbol
#define __CONCAT3(__x, __y, __z) __x ## __y ## __z

//! macros to generically define PIN, PORT and DDR pins etc

#define PINx(__x) __CONCAT3(PIN, __x,)
#define PORTx(__x) __CONCAT3(PORT, __x,)
#define DDRx(__x) __CONCAT3(DDR, __x,)

//#define PINx(__x) __PINx(__x) to be deleted.
//#define PORTx(__x) __PORTx(__x)
//#define DDRx(__x) __DDRx(__x)

//#define __PINx(__x) PIN ## __x
//#define __PORTx(__x) PORT ## __x
//#define __DDRx(__x) DDR ## __x

// registers for setting up the INT0 external interrupt. They have slightly different names on some AVR uC, but function is largely the same
#ifndef EIFR
#define EIFR GIFR
#endif

#ifndef EIMSK
#define EIMSK GIMSK
#endif

#ifndef EICRA 
#define EICRA MCUCR
#endif

#if defined TCNT1 && !defined TCCR1A
#define TCCR1A TCCR1
#define TCCR1B TCCR1
#endif

#ifdef TIMSK0
#define TIMSKx(__x) __CONCAT3(TIMSK, __x, )
#else
#define TIMSKx(__x) TIMSK
#endif

#define CSx0(__x) __CONCAT3(CS, __x, 0)
#define CSx1(__x) __CONCAT3(CS, __x, 1)
#define CSx2(__x) __CONCAT3(CS, __x, 2)
#define CSx3(__x) __CONCAT3(CS, __x, 3)

// prescalers:
#define PRESCALER_STOP(__x) 0
#define PRESCALER_1(__x) _BV(CSx0(__x))
#define PRESCALER_8(__x) __CONCAT3(PRESCALER_8_, __x,)  
#define PRESCALER_1024(__x) __CONCAT3(PRESCALER_1024_, __x,)
#define PRESCALER_1024_0 _BV(CS02) | _BV(CS00)
#define PRESCALER_8_0 _BV(CS01)

// prescalers for timers are defined slighly different for different models:
#ifdef __AVR_ATmega328P__  

#define PRESCALER_8_1 _BV(CS11)
#define PRESCALER_8_2 _BV(CS21)

#define PRESCALER_1024_1 _BV(CS12) | _BV(CS10)
#define PRESCALER_1024_2 _BV(CS22) | _BV(CS21) | _BV(CS20)

#elif defined (__AVR_ATtiny25__) || defined (__AVR_ATtiny45__)

#define PRESCALER_8_1 _BV(CS12)
#define PRESCALER_1024_1 _BV(CS13) | _BV(CS11) | _BV(CS10)

#else
// #error unknown AVR chip
#endif

#define PRESCALER_1024(__x) __CONCAT3(PRESCALER_1024_, __x,)

// different timer modes: (Does this vary for different models?)
#define CTC_MODE(__x) _BV(WGMx1(__x))
#define COMxA0(__x) __CONCAT3(COM, __x, A0)


#define TIMERx_COMPA_vect(__x) __CONCAT3(TIMER, __x, _COMPA_vect)
#define TIMERx_OVF_vect(__x) __CONCAT3(TIMER, __x, _OVF_vect)

#define TOIEx(__x) __CONCAT3(TOIE, __x,)

#define TCCRxB(__x) __CONCAT3(TCCR, __x, B)
#define TCCRxA(__x) __CONCAT3(TCCR, __x, A)
#define OCRxA(__x) __CONCAT3(OCR, __x, A)
#define OCIExA(__x) __CONCAT3(OCIE, __x, A)
#define TCNTx(__x) __CONCAT3(TCNT, __x,)
#define WGMx1(__x) __CONCAT3(WGM, __x,1)

#define nop() do { asm volatile ( "nop"); } while(0)

/** UART relevant **/

#define UCSRxA(__x) __CONCAT3(UCSR, __x, A)
#define UCSRxB(__x) __CONCAT3(UCSR, __x, B)
#define UCSRxC(__x) __CONCAT3(UCSR, __x, C)

#define UCSZx1(__x) __CONCAT3(UCSZ, __x, 1)
#define UCSZx0(__x) __CONCAT3(UCSZ, __x, 0)
#define USBSx(__x) __CONCAT3(USBS, __x,)

#define TXENx(__x) __CONCAT3(TXEN, __x,)
#define RXENx(__x) __CONCAT3(RXEN, __x,)
#define RXCIEx(__x) __CONCAT3(RXCIE, __x,)

#define UDRIEx(__x) __CONCAT3(UDRIE, __x,)

#define TXCx(__x) __CONCAT3(TXC, __x,)
#define UDRx(__x) __CONCAT3(UDR, __x, )
#define UBRRxH(__x) __CONCAT3(UBRR,__x,H)
#define UBRRxL(__x) __CONCAT3(UBRR,__x,L)
#define U2Xx(__x) __CONCAT3(U2X,__x,)

#if defined USART_UDRE_vect && !defined USART0_UDRE_vect
#define USART0_UDRE_vect USART_UDRE_vect
#endif

#if defined USART_RX_vect && !defined USART0_RX_vect
#define USART0_RX_vect USART_RX_vect
#endif

  
  
#define USARTx_UDRE_vect(__x) __CONCAT3(USART, __x, _UDRE_vect)
#define USARTx_RX_vect(__x) __CONCAT3(USART, __x, _RX_vect)

#define power_usartx_enable(__x) __CONCAT3(power_usart,__x,_enable())



#endif
