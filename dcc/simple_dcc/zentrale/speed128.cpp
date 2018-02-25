#include "speed128.h"

Speed128::Speed128(const uint8_t addr, const uint8_t speed) :
  DCC_Packet(4, {addr, 0x3F, uint8_t(0x80 | speed)}) {};

FuncOne::FuncOne(const uint8_t addr) :
  DCC_Packet(3, {addr, 0x80 }) {};

/**
 emergency stop (speed = EMERGENCY_STOP) to all locos (addr = 0).
*/
const Speed128 Speed128::emergency_stop = Speed128(0, Speed128::EMERGENCY_STOP);



