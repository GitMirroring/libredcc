#ifndef SPEED_128_H
#define SPEED_128_H

#include <dcc.h>

typedef enum {FORWARDS, BACKWARDS} Direction;

/** C++ wrapper for plain C dcc_packet */
struct DCC_Packet: public dcc_packet {

 public:
  DCC_Packet(const uint8_t _len, const uint8_t (&_bytes)[MAX_PACKET_LEN]) {
    this->len = _len;
    for(uint8_t i = 0; i < _len; i++) 
      this->pp.byte[i] = _bytes[i];
    //this->bb.byte = _bytes; // is this a deep or swallow copy???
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
  Speed128(const uint8_t address, const uint8_t speed = 0);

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

  void stop() {
    this->set_speed(0);
  }
    
  

  /** flip direction bit of a 128 speed step dcc packet with short address. 
      @param cmd 128 Speed Step Control packet to work on
  */
  void flip_dir() {
    this->pp.byte[2] ^= 0x80;
    this->update_xor();
  }

  void set_dir(const Direction dir) {
    if(dir == FORWARDS) 
      this->pp.byte[2] |= 0x80;
    else if(dir == BACKWARDS)
      this->pp.byte[2] &= 0x7F;
    this->update_xor();
  }


  //! Speed128 packet that stops all locos immediately.
  const static Speed128 emergency_stop;
  const static uint8_t EMERGENCY_STOP=1;
};


class FuncOne : public DCC_Packet {
 public:
  FuncOne(const uint8_t address);
  /** flip a function bit in a Function Group One Instruction dcc packet with
      a short address, ie F1,F2,F3,F4 and F0/FL
      @param func function to toggle 0-4
  */
  void toggle_function(uint8_t func) {
    if (func > 4) return; // F0,F1,F2,F2,F4
    if (func == 0) func = 5;
    this->pp.byte[1] ^= 1 << (func-1);
    this->update_xor();
  }
};

class BasicAccessory: public DCC_Packet {
 public:
  BasicAccessory(const uint16_t address);
  void toggle() {
    this->pp.ba.gate ^= 0x01;
    this->pp.byte[2] ^= 0x01; // update xor check sum
  }
};

#endif
