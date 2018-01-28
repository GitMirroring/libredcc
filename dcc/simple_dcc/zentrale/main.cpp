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

#include <stdio.h>

#include <avr/interrupt.h>
#include <dcc.h>
#include <share/dcc_encoder_core.h>

// remote control
#include "irremote/IRremote.h"
#include "../ir/remote_keys.h"
#include "../ir/ir_setup.h"

// LED display
#include "display/TM1637Display.h"

// short loco address to use.
#define ADDR 3

// initial commands to send.
dcc_packet loco = {
 len: 4,
 pp: { byte: {ADDR, 0x3F, 0x80} } // reverse and stop.
};

dcc_packet func = {
 len: 3,
 pp: { byte : {ADDR, 0x91} } // switch f0 (lights) and f1 on
};


/** set the checksum byte of a dcc packet from its data bytes
    @param cmd dcc packet to update
*/
inline static void update_xor(dcc_packet* const cmd) {
  cmd->len--;
  const uint8_t checksum = xor_checksum(cmd);
  cmd->pp.byte[cmd->len] = checksum;
  cmd->len++;
}

/** update the  128-speed step of a short address command. 
 @todo not used / not tested **/
inline static void set_speed128(dcc_packet* const cmd, const uint8_t speed) {
  cmd->pp.byte[2] &= 0x80; // leave direction bit untouched
  cmd->pp.byte[2] |= (speed & 0x7f);
  update_xor(cmd);
}

inline static void inc_speed128(dcc_packet* const cmd) {
  uint8_t speed = cmd->pp.byte[2] & 0x7F;
  cmd->pp.byte[2] &= 0x80;
  if(speed < 2) speed = 2;
  else if(speed <  0x7F) speed++;
  cmd->pp.byte[2] |= speed;
  update_xor(cmd);
}

inline static void dec_speed128(dcc_packet* const cmd) {
  uint8_t speed = cmd->pp.byte[2] & 0x7F;
  cmd->pp.byte[2] &= 0x80;
  if(speed > 2) speed--;
  else speed = 0;
  cmd->pp.byte[2] |= speed;
  update_xor(cmd);
}

/** flip direction bit of a 128 speed step dcc packet with short address. 
    @param cmd 128 Speed Step Control packet to work on
*/
inline void flip_dir(dcc_packet* const cmd) {
  cmd->pp.byte[2] ^= 0x80;
  update_xor(cmd);
}

/** flip a function bit in a Function Group One Instruction dcc packet with
    a short address, ie F1,F2,F3,F4 and F0/FL
    @param cmd Function Group One Instruction packet to work on.
 */
inline void toggle_function(dcc_packet* const cmd, uint8_t func) {
  if (func > 5) return;
  if (func == 0) func = 5;
  cmd->pp.byte[1] ^= 1 << (func-1);
  update_xor(cmd);
}




IRrecv irrecv;
decode_results results;

TM1637Display display;


int main(void) {


  display.setBrightness(3);
  irrecv.enableIRIn();

  update_xor(&loco);
  update_xor(&func);

  flip_dir(&loco);
  
  sei();

  dcc_on();

  //while(is_dcc_on()) {
  while(1) {
    
    if (irrecv.decode(&results)) {
      const char* s =  get_keyname(results);
      if(s) {
	fputs("Key: ", stdout);
	fputs(s, stdout);
	fputs("\r\n", stdout);
	const uint8_t n = get_key_numval(results.value);
	if (n != 128) display.showNumberDec(n);
      } else {
	fprintf(stdout, "Code: %lx\r\n", results.value);
      }

      switch(results.value) {
      case KEY_0:
	toggle_function(&func, 0);
	break;
      case KEY_1:
	toggle_function(&func, 1);
	break;
      case KEY_PLAY:
	flip_dir(&loco);
	break;
      case KEY_PREV:
	for(int i = 0; i < 10; i++)
	  dec_speed128(&loco);
	break;
      case KEY_NEXT:
	for(int i = 0; i < 10; i++)
	  inc_speed128(&loco);
	break;
      case KEY_EQ:
	set_speed128(&loco, 0); // STOP
	break;
      case KEY_CH:
	set_speed128(&loco, 1); // EMERGENCY STOP
	break;
      case KEY_PLUS:
	dcc_on();
	break;
      case KEY_MINUS:
	dcc_off();
	break;
      }
      irrecv.resume(); // Receive the next value
    }

    // dcc_on(); // debug

    commit_packet(&loco);
    commit_packet(&func);
  }

  return 0;
}
