#include "speed128.h"

Speed128::Speed128(const uint8_t addr, const uint8_t speed) :
  DCC_Packet(4, {uint8_t(addr & 0x7F), 0x3F, uint8_t(0x80 | speed)}) {};

// emergency stop (speed = EMERGENCY_STOP) to all locos (addr = 0).
const Speed128 Speed128::emergency_stop = Speed128(0, Speed128::EMERGENCY_STOP);

FuncOne::FuncOne(const uint8_t addr) :
  DCC_Packet(3, {addr, 0x80 })
{};

BasicAccessory::BasicAccessory(const uint16_t addr) :
  DCC_Packet(3, {
      uint8_t(((addr >> 2) & 0x3F) | 0x80),
	uint8_t(((~(addr >> 6)) & 0x70) | 0x88 | ((addr << 1) & 0x06))
	})
    
{

  // this->pp.ba.addr_l = (addr >> 2); // bits 2,3,4,5,6,7 of addr
  // this->pp.ba.prefix = BA_PREFIX;

  // this->pp.ba.port = addr & 0x3; // bits 0,1 of addr
  // this->pp.ba.on = 1;
  // this->pp.ba.addrnot_h = ~ ( addr >> 8); // bits 8,9,10 of addr
  // this->pp.ba.one = 1;
  // this->update_xor();
};




