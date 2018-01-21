#include<stdio.h>
#include<stdlib.h>

#include<avr/interrupt.h>

#include "irremote/IRremote.h"
#include "remote_keys.h"

#include "display/TM1637Display.h"

IRrecv irrecv;
decode_results results;

static inline const char* get_keyname(int code) {
      switch(results.value) {
      case KEY_REPEAT :
	return "Repeat";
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
	return NULL;
      }
}


TM1637Display display;

static inline uint8_t get_key_numval(int code) {
      switch(results.value) {
      case KEY_REPEAT :
	return 128;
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

int main(void)  __attribute__ ((weak));
int main(void) {

  display.setBrightness(5);

  irrecv.enableIRIn();

  sei();

  while(1) {

    // /*
    if (irrecv.decode(&results)) {
      const char* s =  get_keyname(results.value);
      if(s) {
	fputs("Key: ", stdout);
	fputs(s, stdout);
	fputs("\r\n", stdout);
	uint8_t n = get_key_numval(results.value);
	if (n != 128) display.showNumberDec(n);
      } else {
	fprintf(stdout, "Code: %lx\r\n", results.value);
      }
      irrecv.resume(); // Receive the next value  
    }
    else {
      // fputc(PINB & _BV(PB0) ? '1' : '0', stdout);
      //fputs(itoa(irrecv.rawlen, s, 16), stdout);
    }
    // char* t = itoa(*results.rawbuf, s, 16);
    // fputs(t, stdout);
    // char ch = fgetc(stdin);
  }
}
