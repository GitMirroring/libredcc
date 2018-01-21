#include<stdio.h>
#include<stdlib.h>

#include<avr/interrupt.h>

#include "irremote/IRremote.h"
#include "remote_keys.h"

#include "display/TM1637Display.h"

#include "ir_setup.h"

int main(void)  __attribute__ ((weak));
int main(void) {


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
