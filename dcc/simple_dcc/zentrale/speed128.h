#ifndef SPEED_128_H
#define SPEED_128_H

#include <dcc.h>

/** C++ wrapper for plain C dcc_packet */
struct DCC_Packet: public dcc_packet {

 public:
  DCC_Packet(const uint8_t _len, const uint8_t (&_bytes)[MAX_PACKET_LEN]) {
    this->len = _len;
    for(uint8_t i = 0; i < _len; i++) 
      this->pp.byte[i] = _bytes[i];
    // pp.byte = _bytes;
    this->update_xor();
  }; 

  //! set the checksum byte of this DCC_Packet from its data bytes.
  void update_xor() {
    this->len--;
    const uint8_t checksum = xor_checksum(this);
    this->pp.byte[this->len] = checksum;
    this->len++;
  }

  void set_short_addr(const uint8_t addr) {
    this->pp.byte[0] = addr & 0x7F;
    this->update_xor();
  }
  
};

class Speed128: public DCC_Packet {
 public:
  Speed128(const uint8_t address);

  /** set the  128-speed step of a short address command. */
  void set_speed(const uint8_t speed) {
    this->pp.byte[2] &= 0x80; // leave direction bit untouched
    this->pp.byte[2] |= (speed & 0x7f);
    this->update_xor();
  }

  void inc_speed() {
    uint8_t speed = this->pp.byte[2] & 0x7F;
    this->pp.byte[2] &= 0x80;
    if(speed < 2) speed = 2;
    else if(speed <  0x7F) speed++;
    this->pp.byte[2] |= speed;
    this->update_xor();
  }

  void dec_speed() {
    uint8_t speed = this->pp.byte[2] & 0x7F;
    this->pp.byte[2] &= 0x80;
    if(speed > 2) speed--;
    else speed = 0;
    this->pp.byte[2] |= speed;
    this->update_xor();
}

  /** flip direction bit of a 128 speed step dcc packet with short address. 
      @param cmd 128 Speed Step Control packet to work on
  */
  void flip_dir() {
    this->pp.byte[2] ^= 0x80;
    this->update_xor();
  }

};


class FuncOne : public DCC_Packet {
 public:
  FuncOne(const uint8_t address);
  /** flip a function bit in a Function Group One Instruction dcc packet with
      a short address, ie F1,F2,F3,F4 and F0/FL
      @param cmd Function Group One Instruction packet to work on.
  */
  void toggle_function(uint8_t func) {
    if (func > 5) return;
    if (func == 0) func = 5;
    this->pp.byte[1] ^= 1 << (func-1);
    this->update_xor();
  }
};

#endif
