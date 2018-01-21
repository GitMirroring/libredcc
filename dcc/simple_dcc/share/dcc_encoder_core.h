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

#ifndef DCC_ENCODER_CORE_H
#define DCC_ENCODER_CORE_H 1

#include <inttypes.h>
#include <dcc.h>
#include <share/dcc_encoder_core.h>
#include <avr/types.h>


#ifdef __cplusplus
extern "C" {
#endif // cpp



//! number of one-bits to be sent as preamble.
//! \todo Do I needd to export this as now we have service mode on and off in this compilation unit?
extern uint8_t volatile preamble_len;

/*! to hold the dcc packet to be sent.
  This should in principle be made volatile, but as a change does only
  matter between function calls (isr calls) where dcc_packet is used and we assume
  that functions read from / write back to memory at their start/end
  we can get away without making it volatile.
 */
extern dcc_packet packet; 

#ifdef KMOD

#define dcc_encode_setup(__packet) do {packet = __packet; flag2 = 1} 
#define dcc_encode_has_bit() flag2

#define done_with_packet_hook() /* do nothing at all */
//#define end_of_preamble_hook() { flag2 = == 0};
#define is_new_packet_ready() 1

#else
#endif

//! \todo everything in here must persumably go back into dcc_encoder_hw

//! set up the encoder hardware -- must be implemented in the hw modules
void encoder_init();

//! commits packet to be sent as a DCC signal.
void commit_packet(const dcc_packet* const packet);

//! true if dcc power is on
uint8_t is_dcc_on();

//! switch dcc power on. @return whether successful
bit_t dcc_on();

//! switch dcc power off.
void dcc_off();

//! whether dcc signal is being generated, or output 0/high impedance stated
bit_t is_dcc_on();

//! @return whether a hw fault has happened. Declared here, but defined in hw specific file.
bit_t is_fault();

//! reset fault counter. Declared here, but defined in hw specific file.
void reset_fault_count();

//! get counter of faults. Declared here, but defined in hw specific file.
uint8_t get_fault_count();


//! returns next bit of dcc signal (packets needs to have been set up somewhere
uint8_t next_bit();

//! INTERNAL returns true when there is a new packet available. Called from next_bit();
uint8_t is_new_packet_ready();

//! INTERNAL called from next_bit() to make clear the packet has been dealt with.
void  done_with_packet(); 

//! called from next_bit() to make clear we have finished with the preample.
void  end_of_preamble_hook();

//! Switch encoder to service mode.
void service_mode_on();

//! Switch encoder to operations mode.
void service_mode_off();


#ifdef __cplusplus
}
#endif
#endif
