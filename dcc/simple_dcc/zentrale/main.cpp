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

/**
 @todo analog drive for A0?
 @todo on power on sometimes the display stays dark
 @todo reset display to address display after about 1 sec.
 @todo there must not be analogue voltage on the track during boot and reset
 @todo test functions 2,3,4, and unify code.
 */

#include <stdio.h>

#include <avr/interrupt.h>
#include <share/dcc_encoder_core.h>

// remote control
#include "irremote/IRremote.h"
#include "../ir/remote_keys.h"
#include "../ir/ir_setup.h"

// relevant DCC packets
#include "speed128.h"

// display
#include "display/s7.h"

// short loco address to use.
#define ADDR 3

struct Entry {

private:
  uint8_t addr;
public:
  static uint8_t num_entries; // = 0;
  Speed128 loco;
  FuncOne func;
  Entry(const uint8_t _addr) : addr(_addr), loco(_addr), func(_addr) {};
  Entry(): Entry(0) {
    num_entries++;
  };
  void commit() {
    if(this->addr != 0) {
      commit_packet(&(this->loco));
      commit_packet(&(this->func));
    }
  }
  uint8_t getAddr() {
    return this->addr;
  }
  
#define NUM_ENTRIES 3

  static Entry entries[NUM_ENTRIES];
  static Entry* get(const uint8_t addr) {
    if(addr != 0) {
      for(auto &e : entries) 
	if(e.addr == addr) return &e;
    }
    return NULL;
  }

  static Entry* add(const uint8_t addr) {
    if(addr == 0) return NULL;

    for(auto &e: entries)
      if(e.addr == 0) {
	e.loco.set_short_addr(addr);
	e.func.set_short_addr(addr);
	e.addr = addr;
	num_entries++;
	return &e;
      }
    return NULL;
  }  
};

uint8_t Entry::num_entries = 0;
Entry Entry::entries[NUM_ENTRIES] =  { [0] = Entry(ADDR) };
//Entry Entry::entries[NUM_ENTRIES];

BasicAccessory ba[] = { [0] = BasicAccessory(7),
			[1] = BasicAccessory(8),
			[2] = BasicAccessory(9),
			[3] = BasicAccessory(10),
			[4] = BasicAccessory(11)
};

#undef IRTEST 
#define NORMAL
//#define STEST

#ifdef NORMAL
  
int main(void) {

  IRrecv irrecv;
  decode_results results;
  uint8_t addr = ADDR;

  irrecv.enableIRIn();
  sei();
  dcc_on();

  Entry* current = Entry::get(addr);

  fprintf(s7, "A %2hhx", addr);

  //while(is_dcc_on()) {
  while(1) {
    
    if (irrecv.decode(&results)) {
      /* const char* const s =  get_keyname(results);
	 if(s) {
	 fputs("Key: ", stdout);
	 fputs(s, stdout);
	 fputs("\r\n", stdout);
	 const uint8_t n = get_key_numval(results.value);
	 if (n != 128) fprintf(s7, "\n%d", n);
	 } else {
	 fprintf(stdout, "Code: %lx\r\n", results.value);
	 }
      */

      if(current != NULL) {       // state: loco address is in use
	switch(results.value) {
	case KEY_0:
	  current->func.toggle_function(0);
	  fputs("\nF0", s7);
	  break;
	case KEY_1:
	  current->func.toggle_function(1);
	  fputs("\nF1", s7);
	  break;
	case KEY_2:
	  current->func.toggle_function(2);
	  fputs("\nF2", s7);
	  break;
	case KEY_3:
	  current->func.toggle_function(3);
	  fputs("\nF3", s7);
	  break;
	case KEY_4:
	  current->func.toggle_function(4);
	  fputs("\nF4", s7);
	  break;
	case KEY_PLAY:
	  current->loco.flip_dir();
	  fputs("\nREV", s7);
	  break;
	case KEY_PREV:
	  for(int i = 0; i < 10; i++) 
	    current->loco.dec_speed();
	  fputs("\nSLOW", s7);
	  break;
	case KEY_NEXT:
	  for(int i = 0; i < 10; i++)
	    current->loco.inc_speed();
	  fputs("\nFAST", s7);
	  break;
	case KEY_EQ:
	  current->loco.set_speed(0); // STOP
	  fputs("\nSTOP", s7);
	  break;
	}
      }
      else { // current == NULL, ie an unused loco address
	switch(results.value) { // create short address
	case KEY_100:
	  current = Entry::add(addr);
	  if(current!=NULL) fprintf(s7, "\nA %2hhx", addr);
	  else fputs("\nfull", s7);
	  break;
	}
      }

      // these keys work in all states:
      switch(results.value) {
      case KEY_PLUS:
	dcc_on();
	fputs("\nON", s7);
	break;
      case KEY_MINUS:
	dcc_off();
	fputs("\nOFF", s7);
	break;
      case KEY_CH: // EMERGENCY STOP
	// stop all locos now
	commit_packet(&Speed128::emergency_stop);
	// also reset the speed in all entries we have got:
	for(auto& e : Entry::entries)
	  if (e.getAddr() != 0) {
	    e.loco.set_speed(Speed128::EMERGENCY_STOP);
	  }
	fputs("\nEMRG", s7);
	break;

      case KEY_CH_MINUS: // next address
	addr--;
	current = Entry::get(addr);
	if(current != NULL) fprintf(s7, "\nA %2hhx", current->getAddr());
	else fprintf(s7, "\nU %2hhx", addr);
	break;
      case KEY_CH_PLUS: // previous address
	addr++;
	current = Entry::get(addr);
	if(current != NULL) fprintf(s7, "\nA %2hhx", current->getAddr());
	else fprintf(s7, "\nU %2hhx", addr);
	break;
      case KEY_5:
      case KEY_6:
      case KEY_7:
      case KEY_8:
      case KEY_9:
	const uint8_t n = get_key_numval(results.value) - 5;
	ba[n].toggle();
	fprintf(s7, "\nT %2hhx", n);
	commit_packet(&ba[n]);
	commit_packet(&idle_packet);
	commit_packet(&ba[n]);
	break;
      }
      irrecv.resume(); // Ready to receive the next IR packet.
    }
      
    static uint8_t i = 0;

    if(Entry::num_entries == 0) {
      commit_packet(&idle_packet);
    }
    else {
      // find active addr 
      while( (i < NUM_ENTRIES) && (Entry::entries[i].getAddr() == 0))
	i++;
    
      // last entry?
      if(i == NUM_ENTRIES)
	i = 0;
      else 
	Entry::entries[i++].commit();
    }
  }
  return 0;
}
#elif defined IRTEST

int main(void) {

  IRrecv irrecv;
  decode_results results;

  irrecv.enableIRIn();
  sei();

  fprintf(stdout, "IR Test Running\n");

  while(1) {
    
    if (irrecv.decode(&results)) {

      const char* const s = NULL; // =  get_keyname(results);
      if(s) {
	fputs("Key: ", stdout);
	fputs(s, stdout);
	fputs("\r\n", stdout);
	const uint8_t n = get_key_numval(results.value);
	if (n != 128) fprintf(stdout, "\n%d", n);
      } else {
	fprintf(stdout, "Code: %lx\r\n", results.value);
      }
      irrecv.resume(); // Ready to receive the next IR packet.
    }
  }  
  return 0;
}
#elif defined STEST
#warning "S7 TEST"

int main(void) {

  while(1) {
    fprintf(s7, "\nABCD");
  }
  return -1;

}

#else
#error You did not define what to do.
#endif
