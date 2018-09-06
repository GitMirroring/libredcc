#ifndef ENTRY_H
#define ENTRY_H 1

#include <share/dcc_encoder_core.h>
#include <avr/interrupt.h>
#include <stddef.h>
#include "speed128.h"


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



#endif
