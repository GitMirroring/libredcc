/* 
 * Copyright 2014-2018 André Grüning <libredcc@email.de>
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

/** \file 
    encodes a dcc packet given as a list of bytes and sends it to WHICH OUTPUT pin?
    \todo make this deal with the hardware only and rename it to encoder_hw or similar.
 */

#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdlib.h>
#include <avr/avrutil.h>

#include <dcc.h>

#include <avr/dcc_encoder_hw.h>
#include <share/dcc_encoder_core.h>

#define F_CPU_MHZ (F_CPU / 1000000) //! cpu ticks per us
#define HALF_PERIOD_1 (PERIOD_1 / 2) // us duration of 1 signal.
#define HALF_PERIOD_0 (2*HALF_PERIOD_1) // us duration of 0 signal
#define PRESCALER 8

//! \todo write some error checking guarding against under- and
//! overflow of the TICKS value wrt to the PRESCALER
#define ONE_TICKS ((HALF_PERIOD_1 * F_CPU_MHZ) / PRESCALER)
#define ZERO_TICKS (2*ONE_TICKS)

void hook(const uint8_t, const uint8_t);

/**
   ISR that generates the DCC signal. It queries next_bit to see
   whether it needs to encode a 0 or 1 bit next. 
   It uses timer mode CTC and toggles the DCC signal each time the
   interrupt is called. We set a new period duration every second time
   as the DCC signal consists of a logical 0 followed by a logical 1
   of the same duration. 
 */
ISR(TIMERx_COMPA_vect(DCC_TIMER)) {

  static uint8_t toggle = 0;

  toggle_dcc();
  toggle++;

  // load new period only every second time:
  if((toggle & 0x1) == 0) {
    OCRxA(DCC_TIMER) = next_bit() ? ONE_TICKS : ZERO_TICKS;
  }
  else {
  // const uint8_t  irdata = (PINB & _BV(PB0)) ? 1 : 0; // SPACE : MARK
  //  hook( (OCRxA(DCC_TIMER) == ONE_TICKS) ? 1 : 2, irdata);
  }
}
  
inline static void dcc_signal_off() {

  disable_dcc_signal();
  TCCRxB(DCC_TIMER) = 0; // timer off
 
#ifdef FAULT
  //! disable external level interrupt used for detecting a fault.
  EIMSK &= ~ _BV(INT0); 
#endif // FAULT
}

/*! flag to synchronise between ISR and main thread.
  The following functions and macros try to hide the mechanism of
  synchronisation between ISR and main thread. But essentially the
  ISR checks whether flag is 1 to indicate that the main thread has
  provided a new dcc packet. The ISR sets the flag to 0 to indicate
  that it is done with the packet. The main thread only overwrites
  the packet with a new packet if flag is 0, and then sets flag 1 to
  indicate it has deposited a new packet.
*/
volatile static uint8_t flag = 0; 


/** checks flag whether ISR is still busy with packet. To be called
    only from main thread.
    @return true if ISR is still busy with last packet
*/
static inline uint8_t busy_with_last_packet() {
  return flag;
}

//! indicates how many fauls have happened since the last reset
static volatile bit_t fault_count = 0;

#ifdef FAULT
inline bit_t is_fault() {
  return ( ! (PINx(FAULT_PORT) & FAULT_NOT_PINS)) || ( PINx(FAULT_PORT) & FAULT_PINS) ;
}
#else
inline bit_t is_fault() {
  return false;
}
#endif
   

uint8_t get_fault_count() {
  return fault_count;
}

void reset_fault_count() {
  fault_count = 0;
}



/*! 
   wait until the current packet has been sent (if any) and then
   switch off DCC signal generation.

   @note to be run on the main thread as it manipulates interrupts.

   @note probably the last packet sent will not be recognised by the
   decoders as the concluding 1 might be missing but all internal
   variables will be in a defined state -- so that dcc_on() will start
   at the beginning of the preamble (possibly minus 1 bit)
 */
void dcc_off() {
  while(busy_with_last_packet() && is_dcc_on()) {
    // wait. is_dcc_on ensures is that we do not deadlock when a fault occurs.
  }
  dcc_signal_off();
}

/*! switches dcc signal generation on.
  Must not be called from an ISR.
  @post Global interrupts will be enabled */
bit_t dcc_on() {

  /* don´t do anything if we are not running altogether or there is a fault. */
  if (is_dcc_on() || is_fault() ) return false;

  // start timer with prescaler 8.
  TCCRxB(DCC_TIMER) = PRESCALER_8(DCC_TIMER); 
  enable_dcc_signal();

#ifdef FAULT
  // enable fault interrupt.
  EIFR &= ~_BV(INTF0);
  EIMSK |= _BV(INT0); 
#endif // FAULT

  // send three idle packets to clear our throat.
  commit_packet(&idle_packet);
  commit_packet(&idle_packet);
  commit_packet(&idle_packet);

  return true;
}

#ifdef FAULT

/*! switch off dcc signal generation immediately. 

  Sets the DCC output to 0 or neutral and aborts the current package
  being sent. Does some cleanup of states to ensure a smooth restart
  of dcc generation when the dcc generarion resumes via a call
  dcc_on(). 
*/
ISR(INT0_vect) 
{
  // set dcc output pin to 0/high impedance and stop generating timer interrupts.
  dcc_signal_off();
  if (fault_count != -1) fault_count++;
}
#endif // FAULT

void init_encoder() __attribute__((naked)) __attribute__((section(".init8")));
void init_encoder() {

  TCCRxA(DCC_TIMER) = CTC_MODE(DCC_TIMER);
  
  PORTx(DCC_PORT) &= ~(DCC_PINS | ENABLE_PINS); // switch off
  PORTx(DCC_PORT) |= DCC_NOT_PINS | ENABLE_NOT_PINS; // switch on
  DDRx(DCC_PORT) |= DCC_PINS | DCC_NOT_PINS | ENABLE_PINS | ENABLE_NOT_PINS; // make output

#if defined MOTOR_SHIELD
  // if we have a second motor output
  PORTD &= ~ _BV(PD3);
  DDRD |= _BV(PD3);
#elif defined PLAIN
  // toggle OCxA0 pin on compare match  
  TCCRxA(DCC_TIMER) |= _BV(COMxA0(DCC_TIMER)) ; 
#endif // MOTOR_SHIELD
  OCRxA(DCC_TIMER) = ONE_TICKS; // should be 116 with the current settings
						   // for a one as the
						   // default with
						   // 58us duration
						   // (and it will be
						   // 232 for a zero
						   // -- so fits into
						   // the register!
  TIMSKx(DCC_TIMER) = _BV(OCIExA(DCC_TIMER)); // enable interrupt for compare match A

  // for a clean start
  TCCRxB(DCC_TIMER) = 0;
}

#ifdef FAULT

/** This assumes the shortcut signal is given via an open-collector
    output pulled to zero. */
void init_shortcut() __attribute__((naked)) __attribute__((section(".init8")));
void init_shortcut() {
  
  // Make FAULT_PINS input and pull them up or down.
  DDRx(FAULT_PORT) &= ~ ( FAULT_NOT_PINS || FAULT_PINS );
  PORTx(FAULT_PORT) |= FAULT_NOT_PINS;
  PORTx(FAULT_PORT) &= ~FAULT_PINS;
  

  // trigger external intrrupt by zero level.
  EICRA &= ~ (_BV(ISC00) || _BV(ISC01));

  // alternatively trigger by falling edge
  // EICRA &= ~ _BV(ISC00);
  // EICRA |= _BV(ISC01);
}

#endif // FAULT

/** To be called from the routine that provides the new packets 
we must make sure this is translated into something atomic 
blocks hard on flag! Must not be called from an ISR **/
void commit_packet(const dcc_packet* const new_packet) {
  while(flag && is_dcc_on()); // wait until last packet has been processed
               // better sleep here instead?
  packet = *new_packet; // this operation is not atomic, it copies the packet
  flag = 1; // but should not do any harm, because this one is atomic
}


/*! \return true (power_on) if we are currently generating a dcc
  signal, otherwise power_off. */
inline bit_t is_dcc_on() {
  return TCCRxB(DCC_TIMER) != 0;
}


// interprocess communication:
 
/**
   notify that ISR is done with current packet and hence global
   variable packet can be set to a new packet. Only to be called from ISR.
*/
void done_with_packet() {
  flag = 0;
}


/**
   checks flag whether new packet is available. Only to be called from
   within ISR.

   @return true if new packet is available.
*/
uint8_t is_new_packet_ready() {
  return flag;
}

/**
 * a hook that is called when the preample has finished -- nothing to
 * do for the AVR ISR implementation. 
 */
void end_of_preamble_hook() {
  // nothing to do
  return;
}

void encoder_init() {
  // noting to do as the init is done automatically
  return;
}
       
/*
void exit(int x) {
  while(1) {
    nop();
  }
}
*/

