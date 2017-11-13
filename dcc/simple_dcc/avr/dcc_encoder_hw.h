/* 
 * Copyright 2014, 2017 André Grüning <libredcc@email.de>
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
#ifndef DCC_ENCODER_HW_H
#define DCC_ENCODER_HW_H 1

#include <avr/io.h>
#include <dcc.h>
#include <avr/chip.h>
#include <share/dcc_encoder_core.h>
#include "types.h"


#ifdef __cplusplus
extern "C" {
#endif // cpp

  //! switches signal generation on
  void dcc_on();

  /** switches dcc signal generation off, however waits until current
      packet has been sent. Restart DCC with dcc_on() */
  void dcc_off();

  //! decide whether we compile with or without shortcut alarm
  // #define FAULT 1
#undef FAULT

#ifdef FAULT
  /*! \return whether a fault is triggered. */
  //#define is_fault() (PINx(FAULT_PORT) & _BV(FAULT_NOT_PIN)) == 0)
  //! switches dcc off immediately. 
  void emergency_dcc_off();
#endif // FAULT
  
#ifdef __cplusplus
}
#endif

#endif
