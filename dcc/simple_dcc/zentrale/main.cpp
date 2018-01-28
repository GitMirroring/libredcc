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
#include <share/dcc_encoder_core.h>

// remote control
#include "irremote/IRremote.h"
#include "../ir/remote_keys.h"
#include "../ir/ir_setup.h"

// LED display
#include "display/TM1637Display.h"

#include "speed128.h"

// short loco address to use.
#define ADDR 3

// initial commands to send.
class Speed128 loco(ADDR);
class FuncOne func(ADDR);

IRrecv irrecv;
decode_results results;

TM1637Display display;


int main(void) {


  display.setBrightness(3);
  irrecv.enableIRIn();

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
	func.toggle_function(0);
	break;
      case KEY_1:
	func.toggle_function(1);
	break;
      case KEY_PLAY:
	loco.flip_dir();
	break;
      case KEY_PREV:
	for(int i = 0; i < 10; i++)
	  loco.dec_speed();
	break;
      case KEY_NEXT:
	for(int i = 0; i < 10; i++)
	  loco.inc_speed(); 
	break;
      case KEY_EQ:
	loco.set_speed(0); // STOP
	break;
      case KEY_CH:
	loco.set_speed(1); // EMERGENCY STOP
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
