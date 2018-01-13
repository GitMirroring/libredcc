/* 
 * Copyright 2018 André Grüning <libredcc@email.de>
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


/** @file @todo should I do this for the bbc micro bit? What inputs and output does that have? */

#include <avr/interrupt.h>
#include <dcc.h>
#include <share/dcc_encoder_core.h>

// short loco address to use.
#define ADDR 0x3 

// initial commands to send.
dcc_packet loco = {
 len: 4,
 pp: { byte: {ADDR, 0x3F, 0x80} } // forward and stop.
};

dcc_packet func = {
 len: 3,
 pp: { byte : {ADDR, 0x91} } // switch f0 (lights) and f1 on
};

/** updte  short address command thatx sets the 128-speed  **/
inline void update_speed(dcc_packet* const cmd, const uint8_t speed) {
  cmd->pp.byte[2] &= 0x80; // leave direction bit untouched
  cmd->pp.byte[2] |= (speed & 0x7f);
}


/** flip direction bit in a 128 Speed Step Control dcc packet with
    a short address.
    @param cmd 128 Speed Step Control packet to work on
*/
inline void flip_dir(dcc_packet* const cmd) {
  cmd->pp.byte[2] ^= 0x80; 
}

/** flip a function bit in a Function Group One Instruction dcc packet with
    a short address. 
    @param cmd Function Group One Instruction packet to work on.
 */
inline void toggle_function(dcc_packet* const cmd, uint8_t func) {
  if (func > 4) return;
  if (func == 0) func = 4;
  cmd->pp.byte[1] ^= 1 << (func-1);
}

/** set the byte of a dcc packet to the xor checksom value.
    @param cmd dcc packet to update
*/
inline void update_xor(dcc_packet* cmd) {
  cmd->len--;
  uint8_t checksum = xor_checksum(cmd);
  cmd->pp.byte[cmd->len] = checksum;
  cmd->len++;
}

int main(void) {

  update_xor(&loco);
  update_xor(&func);

  flip_dir(&loco);
  
  sei();

  dcc_on();

  while(is_dcc_on()) {
    // while(1) {
    // read speed and update
    // read buttons and poti if any.
    
    // dcc_on(); // debug

    commit_packet(&loco);
    commit_packet(&func);
  }

  return 0;
}



