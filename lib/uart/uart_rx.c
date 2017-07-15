/* @file
 *
 * Copyright 2014, 2017 André Grüning <libredcc@email.de>
 *
 * This file is part of LibreDCC
 *
 * LibreDCC is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 *
 * LibreDCC is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with LibreDCC.  If not, see <http://www.gnu.org/licenses/>.
 */

#include <avr/interrupt.h>
#include <string.h>
#include <uart.h>
#include <avr/avrutil.h>

/** 
 * initialises the UART for sending.
 *
 * \pre make sure uart_init is also linked into the excutable for receiving.
 * 
 * @todo ATmega328p has an internal receive buffer of two bytes. We
 * probably do not need a receiver buffer as serial transmission is
 * slow compared to CPU freq of the AVR? 
 */
void init_uart_rx() __attribute__((naked)) __attribute__((section(".init8")));
void init_uart_rx() {

  /*! @todo  is the below redundant or was it only necessarey because of the arduino bootloader?
    setup RXD0 pin (doubling as PORTD0, PD0) */
  //  PORTD &= ~(_BV(PD0));  // for 328p
  // DDRD &= ~(_BV(PD0));
  // PORTD &= ~(_BV(PD2));  // for 32u4
  // DDRD &= ~(_BV(PD2));
   #warning check the above!
	     
  // enable reciever and enable the receive interrupt:
  UCSRxB(UART) |= _BV(RXENx(UART)) | _BV(RXCIEx(UART));
}

//! length of receiver buffer
#define RX_BUFFER_LEN 64 

//! the receiver buffer
volatile static uint8_t rx_buffer[RX_BUFFER_LEN];

//! index of the buffer position to be written to next
volatile static uint8_t rx_write_idx = 0;

//! index of the buffer position to be read next
volatile static uint8_t rx_read_idx = 0;

//! normalise index into receiver puffer
#define RX_IDX(__x) ( (__x) % (RX_BUFFER_LEN ) )


/** 
 ISR that reads a byte from the UART into the rd buffer

 \todo improve dealing with buffer overruns.
*/
ISR(USARTx_RX_vect(UART)) {

  // is there still space in the receiver buffer?
  if(rx_write_idx == rx_read_idx + RX_BUFFER_LEN) {
    // no space left
    rx_buffer[RX_IDX(rx_write_idx-1)] = '$'; // marker that we had a buffer overflow. // only for debugging
    UCSRxB(UART) &= ~ (_BV(RXCIEx(UART))); // disable the receiver (ourselves) until we are reenabled when the buffer has been cleared.
  }
  else {
    // still space
    rx_buffer[RX_IDX(rx_write_idx++)] = UDRx(UART);
  }
}

/** 
    gets a byte from the buffer or blocks until one is there

    \pre caller must make sure that interrupts are enabled when this 
      method is called as it relies on the buffer being filled by the
      uart 
    \pre  it must not be called from an other interrupt
    handler

    @todo write a proper non-blocking version.

*/
unsigned char uart_getc_buffered() {

  // receive buffer empty? -- Wait.
  while(rx_read_idx == rx_write_idx) {
    // \todo: possibilty sleep while waiting?
  }

  const unsigned char ch = rx_buffer[RX_IDX(rx_read_idx++)];
  // enable receiver interrupt as buffer can't be empty now.
  UCSRxB(UART) |= (_BV(RXCIEx(UART))); 
  return ch;
}

//! @return number of bytes ready to be read from the buffer.
uint8_t uart_rx_received() {
  return rx_write_idx - rx_read_idx; 
}
