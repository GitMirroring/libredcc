#ifndef SPEED_128_H
#define SPEED_128_H

#include <dcc.h>

class DCC_Packet: dcc_paket() {

  
 public:
  //! set the checksum byte of this DCC_Packet from its data bytes.
  void update_xor() {
    this->len--;
    const uint8_t checksum = xor_checksum(this);
    this->pp.byte[this->len] = checksum;
    this->len++;
  }
}
  


  
}

class Speed128: DCC_Packet() {
  
}


#endif
