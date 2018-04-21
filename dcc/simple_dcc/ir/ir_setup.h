#ifndef IR_SETUP_H
#define IR_SETUP_H 1

#include <avr/io.h>
#include "remote_keys.h"

#define IR_PIN(x) PINB
#define IR_DDR(x) PB0

static inline const char* get_keyname(decode_results& results) {
      switch(results.value) {
#ifdef KEY_REPEAT
      case KEY_REPEAT :
	return "Repeat";
#endif
      case KEY_1:  
	return "1";
      case KEY_2:  
	return "2";
      case KEY_3:  
      	return "3";
      case KEY_4:
	return "4";
      case KEY_5:
	return "5";
      case KEY_6:
	return "6";
      case KEY_7:
	return "7";
      case KEY_8:
	return "8";
      case KEY_9:
	return "9";
      case KEY_0:
	return "0";
      case KEY_100:
	return "100+";
      case KEY_200:
	return "200+";
      case KEY_CH_MINUS:  
	return "CH-";
      case KEY_CH:  
	return "CH";
      case KEY_CH_PLUS:  
	return "CH+";
      case KEY_PREV:
	return "Prev";
      case KEY_NEXT:  
	return "Next";
      case KEY_PLAY:
	return "Play";
      case KEY_MINUS:
	return "-";
      case KEY_PLUS:  
	return "+";
      case KEY_EQ:
	return "EQ";
      default:
	return (const char*) (0);
      }
}

static inline uint8_t get_key_numval(const unsigned long code) {
      switch(code) {
#ifdef KEY_REPORT
      case KEY_REPEAT :
	return 128;
#endif
      case KEY_1:  
	return 1;
      case KEY_2:  
	return 2;
      case KEY_3:  
      	return 3;
      case KEY_4:
	return 4;
      case KEY_5:
	return 5;
      case KEY_6:
	return 6;
      case KEY_7:
	return 7;
      case KEY_8:
	return 8;
      case KEY_9:
	return 9;
      case KEY_0:
	return 0;
      case KEY_100:
	return 100;
      case KEY_200:
	return 200;
      case KEY_CH_MINUS:  
	return 16;
      case KEY_CH:  
	return 17;
      case KEY_CH_PLUS:  
	return 18;
      case KEY_PREV:
	return 32;
      case KEY_NEXT:  
	return 33;
      case KEY_PLAY:
	return 34;
      case KEY_MINUS:
	return 64;
      case KEY_PLUS:  
	return 65;
      case KEY_EQ:
	return 66;
      default:
	return -1;
      }
}





#endif
