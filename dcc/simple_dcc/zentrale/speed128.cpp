#include "speed128.h"

Speed128::Speed128(const uint8_t addr, const uint8_t speed) :
  DCC_Packet(4, {uint8_t(addr & 0x7F), 0x3F, uint8_t(0x80 | speed)}) {};

// emergency stop (speed = EMERGENCY_STOP) to all locos (addr = 0).
const Speed128 Speed128::emergency_stop = Speed128(0, Speed128::EMERGENCY_STOP);

FuncOne::FuncOne(const uint8_t addr) :
  DCC_Packet(3, {addr, 0x80 })
{};

/**
   @todo check whether shifting by 6 is ok -- doesn't it have to be by 5?
 */
BasicAccessory::BasicAccessory(const uint16_t addr) :
  
  DCC_Packet(3, {
      uint8_t(((addr >> 2) & 0x3F) | 0x80),
	uint8_t(((~(addr >> 6)) & 0x70) | 0x88 | ((addr << 1) & 0x06))
	})
  #warning  Check the shifting by 6 -- does it not have to be by 5 -- cp CommandStation.py
{};


