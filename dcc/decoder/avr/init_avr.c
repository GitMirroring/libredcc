/* 
 * Copyright 2014-2016 André Grüning <libredcc@email.de>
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
 * along with LibreDCC. If not, see <http://www.gnu.org/licenses/>.
 */

/** \file
 */

#include <avr/io_hw.h>
#include <avr/io.h>
#include <share/io.h>
#include <avr/sleep.h>
#include <avr/power.h>
#include <avr/chip.h>
//#include <share/port.h>


#if 0
FUSES = {
  .low = LFUSE_DEFAULT,
  .high = HFUSE_DEFAULT,
  .extended = EFUSE_DEFAULT
  #error before setting the fuses, read them from the ARDUINO
};
#elif defined __AVR_ATtiny25__ || defined __AVR_ATtiny45__
FUSES = {
  .low = LFUSE_DEFAULT | ~(FUSE_CKDIV8), // make F_CPU 8 MHz from inbuilt RC oscillator
  // make RESET pin normal gpio pin, avoid erasing EEPROM, and enable BOD at about 2.8Volst 
  //  .high = HFUSE_DEFAULT & FUSE_RSTDISBL & FUSE_EESAVE & FUSE_BODLEVEL1, 
  .high = HFUSE_DEFAULT, //& FUSE_EESAVE & FUSE_BODLEVEL1,  // take out
							 // RSTDISBL
							 // as it
							 // seems I
							 // can't then
							 // low
							 // voltage
							 // programme
							 // :-( 
  .extended = EFUSE_DEFAULT
};
#else
#warning no fuses being programmed or unknown architecure
#endif

#if 0
/*! When all is setup, processing occurs only on interrupts for avr,
  so we try to save energy by sleeping. 
  This function is only needed if all processing is done on interrupts */
void exit() __attribute__((naked)) __attribute__((noreturn));
void exit(int retval) {
  set_sleep_mode(SLEEP_MODE_IDLE);
  while(1) {
    sleep_enable();
    sleep_cpu();
  }
}
#endif

/*! to be executed before any setup of the individual modules.
  essentially does some clean up after the Arduino bootloader and
  switches off all devices. Variavles must be initialised when calling this.
*/
void init_avr() __attribute__((naked)) __attribute__((section(".init5"))); 
void init_avr() {

  // the arduino bootloader not only leaves PD0 and PD1 in UART mode,
  // it also seems to enable and then not disable the eeprom
  // interrupt:  
  EECR &= ~(_BV(EERIE));
  power_all_disable(); // to save as much power as possible.

    // to allow entering progmode at power on if we have few pins and do not want to sacrifice the reset pin:
#ifdef HELPERPIN
#ifdef HELPERLOW 
#warning Assumning helper input is low in inactive state
  // if high then button is depressed (because external circuit pulls it down) 
  if (PINx(IOPORT) & _BV(HELPERPIN)) { 
    INCR(button_count, NUM_PORTS);
    while (PINx(IOPORT) & _BV(HELPERPIN)) {} // wait for button release
  }
#else // helper input is high in inactive state
#warning Assuming helper input is high in inactive state
  // if low then button is depressed (because external circuit or internal pull-up pulls it up)
  PORTx(IOPORT) |= _BV(HELPERPIN); // pull up on
  //nop(); // wait one clock cycle for effect of output manipulation to propagate to input latch.
  if (! (PINx(IOPORT) & _BV(HELPERPIN))) { 
    INCR(button_count, NUM_PORTS);
    while (! ((PINx(IOPORT) & _BV(HELPERPIN)))) {} // wait for button release
  }
  PORTx(IOPORT) &= ~_BV(HELPERPIN); // pull up off, restore state as after reset.
#endif
   #warning Using HELPERPIN as reset button
#endif


}
