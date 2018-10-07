#ifndef SPEED_128_H
#define SPEED_128_H

#include <dcc.h>

typedef enum {FORWARDS, BACKWARDS} Direction;

/** C++ wrapper for plain C dcc_packet */
struct DCC_Packet: public dcc_packet {

 public:
  /** create a new DCC packet and calculate its checksum.
      @param len length of the backed in number of bytes including the checksum byte.
      @param _bytes 8bit byte values of this packet.
   */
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

  /**
     set the address of a short address packet.
     @param addr the address of the loco
  */
  void set_short_addr(const uint8_t addr) {
    this->pp.byte[0] = addr & 0x7F;
    this->update_xor();
  }
};

/**
   A 128 Speed Step Control Instruction, see NMRA standard S9.2.1.
 */
class Speed128: public DCC_Packet {
 public:
  Speed128(const uint8_t address, const uint8_t speed = 0);

  /** set the  128-speed step of a short address command. 
      @param speed speed in the range 0-127. Note that speed 1 is
      interpreted as emergency stop, see NNRA standard S9.2.1.  
  */
  void set_speed(const uint8_t speed) {
    this->pp.byte[2] &= 0x80; // leave direction bit untouched
    this->pp.byte[2] |= (speed & 0x7f);
    this->update_xor();
  }

  /**
     Increment the speed step of this packet by one. 
     This method is aware of the valid range speed steps and of the
     emergence stop steep step and also updates the checksum.
   */
  void inc_speed() {
    uint8_t speed = this->pp.byte[2] & 0x7F;
    this->pp.byte[2] &= 0x80;
    if(speed < 2) speed = 2;
    else if(speed <  0x7F) speed++;
    this->pp.byte[2] |= speed;
    this->update_xor();
  }

  /**
     Decrement the speed stop of this packet by one.
     This method is aware of the valid range speed steps and of the
     emergence stop steep step and also updates the checksum.
  */
  void dec_speed() {
    uint8_t speed = this->pp.byte[2] & 0x7F;
    this->pp.byte[2] &= 0x80;
    if(speed > 2) speed--;
    else speed = 0;
    this->pp.byte[2] |= speed;
    this->update_xor();
  }

  /**
    Set the speed of this packet to stop.
  */
  void stop() {
    this->set_speed(0);
  }
    
  /** Flip direction bit of a 128 speed step dcc packet with short
      address und update checksum.
    */
  void flip_dir() {
    this->pp.byte[2] ^= 0x80;
    this->update_xor();
  }

  /**
     Set direction of this packet.
     @param dir the direction to set.
   */
  void set_dir(const Direction dir) {
    if(dir == FORWARDS) 
      this->pp.byte[2] |= 0x80;
    else if(dir == BACKWARDS)
      this->pp.byte[2] &= 0x7F;
    this->update_xor();
  }

  //! speed step that corresponds to emergence stop.
  const static uint8_t EMERGENCY_STOP=1;

  //! Speed128 packet that stops all locos immediately.
  const static Speed128 emergency_stop;

};

/**
   A function group one instruction, see NNRC StandardS-9.2.1.
   This sets F0 (light), F1-F4.
 */
class FuncGroupOne : public DCC_Packet {
 public:
  /**
     Create a function group one instruction with the given address and F0-F4 all off.
     @param address short address of the loco
  */
  FuncGroupOne(const uint8_t address);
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

/** A Function Group Two Instruction, see NNRA Standard 9.2.1 */
class FuncGroupTwo : public DCC_Packet {
 public:
  /** create a function group two instruction with all relevant
      function F5-F8 or F9-F12 respectively switched up.
      @param address short loco address
      @param high if true packet is for functions F9-F12, and for
      F5-F8 otherwise.
  **/
  FuncGroupTwo(const uint8_t address, const bool high = false);
  char toggle_function(uint8_t func) {
    func-= 5;
    // high or low packet?
    if((this->pp.byte[1] & 0x10) == 0) func-= 4; 
    if(func > 3) return 'E';
    this->pp.byte[1] ^= 1 << func;
    // this->pp.byte[2] ^= 1 << func; // update_xor
    this->update_xor();
    return '0' + func;
  }
};

/** A Basic Accessory Decoder Packet, see NMRA Standard 9.2.1.
 */
class BasicAccessory: public DCC_Packet {
 public:
  /**
     create a basic accessory decoder packet. 
     Note: 
     - We use the 2 higher port bits together with the 9 bit
       address to form an 11 bit address of the accessory.
     - The produced packet is an "on" packet for the relevant output.
  @param address 11 bit address of the accessory
  */
  
  BasicAccessory(const uint16_t address);
  /**
     Toggle the gate bit of this instruction. Note: This bit determins
     which of the two outputs of addressed accessory is activated 
  */
  void toggle() {
    this->pp.ba.gate ^= 0x01;
    this->pp.byte[2] ^= 0x01; // update xor check sum
  }
};

#endif
