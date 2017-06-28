/* 
 * Copyright 2014-2016 André Grüning <libredcc@email.de>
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
 * along with LibreDCC. If not, see <http://www.gnu.org/licenses/>.
 */
#include <avr/eeprom_hw.h>
#include <ba.h>

#define MAKE_BA_PORTID(__address) ( \
				((BA_PORTADDR2ADDR_L(__address) & 0x3F) << 0) + \
				(BA_PREFIX << 6) +			\
				(0 << 8) +				\
				((BA_PORTADDR2PORT(__address) & 0x3) << 9) + \
				(1 << 11) +				\
				((BA_PORTADDR2ADDR_HNOT(__address) & 0x7) << 12) +	\
				(1 << 15))

uint16_t port_id_eeprom[NUM_PORTS] EEMEM = {MAKE_BA_PORTID(1001), MAKE_BA_PORTID(1002)};


