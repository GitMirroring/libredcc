/** 
    implement a pendel.

    @todo use own ISR or poll in ISR that generates DCC signal?
*/
#include <avr/interrupt.h>
#include <avr/io.h>
#include <stddef.h>

#include "pendel.h"

#ifdef DEBUG
// display for debugging only
#include "display/s7.h"
#endif


#define LEFT 1
#define RIGHT 2

typedef void* State (Entry* const);
State* state = NULL;
volatile bool left = false;
volatile bool right = false;

static State* MovingRight(Entry* const loco);


void pendel_init(Entry* const loco) {

  // hw level init :
  
  // make input
  DDRB &= ~(_BV(LEFT) | _BV(RIGHT));
  // switch on pull-ups
  PORTB |= (_BV(LEFT) | _BV(RIGHT));

  // enable pins for change interrupt
  PCMSK0 |= _BV(LEFT) | _BV(RIGHT);
  // PCINT0 is PORTB
  // PCINT2 is PORTD
  // PCINT1 is PORTC

  // clear pending change interrupts
  // reset the corresponding flags.
  PCIFR |= _BV(PCIF0);
  
  // enable pin change interrupt for bank of pins
  PCICR |= _BV(PCIE0); // | _BV(PCIE1) | _BV(PCIE2);

  /******************************************/
  
  // high level init:
  state = (State*) MovingRight(loco);
  left = false;
  right = false;
}

ISR(PCINT0_vect) {
  if ( not (PINB & _BV(LEFT))) left = true;
  if ( not (PINB & _BV(RIGHT))) right = true;
}  // interrupt flag auto-clears on execution of isr.

// typedef enum Event (LEFT, RIGHT);

//class State {
//  virtual void onEvent(Event& e);
//  static State& state;
//};


static State* WaitLeft(Entry* const dummy);


static State* MovingLeft(Entry* const loco) {

#ifdef DEBUG
  fprintf(s7,"B");
#endif

  if(left == false) {
    loco->loco.set_dir(BACKWARDS);
    loco->loco.set_speed(PENDEL_SPEED);
    return (State*) MovingLeft;
  }
  else {// left == true
    loco->loco.stop();
    right = false;
    return (State*) WaitLeft;
  }
}

static State* WaitLeft(Entry* const dummy) {
#ifdef DEBUG
  fprintf(s7,"0");
#endif
  return (State*) MovingRight;
}

static State* WaitRight(Entry* const dummy);

static State* MovingRight(Entry* const loco) {

#ifdef DEBUG
  fprintf(s7, "F");
#endif
  if(right == false) {
    loco->loco.set_dir(FORWARDS);
    loco->loco.set_speed(PENDEL_SPEED);
    return (State*) MovingRight;
  }
  else {// right == true
    loco->loco.stop();
    left = false;
    return (State*) WaitRight;
  }
}

static State* WaitRight(Entry* const dummy) {
#ifdef DEBUG
  fprintf(s7, "1");
#endif
  return (State*) MovingLeft;
}

void pendel(Entry* const loco) {
#ifdef DEBUG
  fprintf(s7,"\n");
  if(left) fprintf(s7,"L");
  if(right) fprintf(s7,"R");
#endif
  state = (State*) state(loco);
}
