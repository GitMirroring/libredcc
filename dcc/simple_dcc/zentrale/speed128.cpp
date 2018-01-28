#include "speed128.h"

Speed128::Speed128(const uint8_t addr) :
  DCC_Packet(
	     4,
	     (uint8_t[MAX_PACKET_LEN] ){addr, 0x3F, 0x00}) {};

FuncOne::FuncOne(const uint8_t addr) :
  DCC_Packet(3,
	     (uint8_t[MAX_PACKET_LEN]){addr, 0x80 }) {};




