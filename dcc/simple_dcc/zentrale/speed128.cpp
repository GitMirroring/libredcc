#include "speed128.h"

Speed128::Speed128(const uint8_t addr, const uint8_t speed) :
  DCC_Packet(4, {uint8_t(addr & 0x7F), 0x3F, uint8_t(0x80 | speed)}) {};

// emergency stop (speed = EMERGENCY_STOP) to all locos (addr = 0).
const Speed128 Speed128::emergency_stop = Speed128(0, Speed128::EMERGENCY_STOP);

FuncGroupOne::FuncGroupOne(const uint8_t addr) :
  DCC_Packet(3, {addr, 0x80 })
{};

FuncGroupTwo::FuncGroupTwo(const uint8_t addr, const bool high) :
  DCC_Packet(3, {addr, high ? 0xA0 : 0xB0}) 
{};

/**
   @todo check whether shifting by 6 is ok -- doesn't it have to be by 5?
   On the packet level the adresss is parsed as 11 bits HHHLLLLLLDD
   where 
   - HHH are 3 bits high address, 
   - LLLLLL 6 bits low address,
   - and DD 2 bits port address.
   
   - The operation
     (addr << 1) & 0x6 isolates bits DD and shifts them into DD0
     position.
   - The operation (addr >> 2) & 0x3F isolates the LLLLLL bits.
   - The operation (addr >> 4) shift the bits into the position
     HHHLLLL, and this is anded with 0x70 to yield HHH0000 (before
     that the HHH bits inverted)

     @todo test with very high addresses!
 */
BasicAccessory::BasicAccessory(const uint16_t addr) :
  
  DCC_Packet(3, {
      uint8_t(((addr >> 2) & 0x3F) | 0x80),
	uint8_t(((~(addr >> 4)) & 0x70) | 0x88 | ((addr << 1) & 0x06))
	})
{};


