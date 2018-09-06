# Arduino micro
# MCU_TARGET = atmega32u4
# CHIP = m32u4
# PROGRAMMER = avr109

# normal Arduino Uno:
ARCH ?= avr
MCU_TARGET ?= atmega328p
DEVICE ?= /dev/ttyACM0
CHIP ?= m328p
F_CPU ?= 16000000
PROGRAMMER ?= arduino


PRG = main
OBJ = $(PRG).o ../avr/dcc_encoder_hw.o ../share/dcc_encoder_core.o speed128.o pendel.o

OBJ+= irremote/irRecv.o irremote/IRremote.o irremote/ir_NEC.o 
OBJ+= display/TM1637Display.o display/s7.o

# only for testing / debugging:
# OBJ+= irremote/ir_Sony.o
# OBJ+= irremote/ir_Sanyo.o
# OBJ+= irremote/ir_Mitsubishi.o
# OBJ+= irremote/ir_RC5_RC6.o
# OBJ+= irremote/ir_Panasonic.o
# OBJ+= irremote/ir_LG.o
# OBJ+= irremote/ir_JVC.o
# OBJ+= irremote/ir_Samsung.o
# OBJ+= irremote/ir_Whynter.o
# OBJ+= irremote/ir_Aiwa.o
# OBJ+= irremote/ir_Denon.o


LIBS = -ldcc -luart -lacm

OPTIMIZE = -O2

ifeq ($(MCU_TARGET), atmega32u4)
FEATURES = -u acm_init
else
FEATURES = -u uart_init -u stdio_init #-u lok
endif

DEFS = -D F_CPU=$(F_CPU) -U DEBUG -D PLAIN=1 #-D FAULT=1 # -D MOTOR_SHIELD # #-D L620x=1 #-D PLAIN=1 # -D XDUINO_SHIELD=1 #
INCLUDE_DIRS = -I ../../include -I ../../../include -I ../
LIB_DIRS = -L ../../lib/$(ARCH)/$(MCU_TARGET) -L ../../../lib/$(ARCH)/$(MCU_TARGET) -L ../../../lib/acm/

CXX = avr-g++
CC = avr-gcc
AS = avr-gcc
LD = avr-g++

CFLAGS = -std=gnu++11 -g -Wall $(OPTIMIZE) -mmcu=$(MCU_TARGET) $(DEFS) $(INCLUDE_DIRS) # -fno-jump-tables -
CXXFLAGS = $(CFLAGS) -fno-threadsafe-statics 
#CXXFLAGS = $(CFLAGS) -fno-threadsafe-statics -fexceptions


LDFLAGS = -g -Wall $(OPTIMIZE) -mmcu=$(MCU_TARGET) $(FEATURES) $(LIB_DIRS) 
#LDFLAGS = -g -Wall $(OPTIMIZE) -mmcu=$(MCU_TARGET) -lstdc++ -u uart_init -u lok -L $(LIB_DIR) 
AFLAGS = -g -Wall -mmcu=$(MCU_TARGET) $(DEFS) -c

OBJCOPY = avr-objcopy
OBJDUMP = avr-objdump

all: hex ehex

# compiling is done by an implicit rule.

# assembling:

%.o: %.S
	$(AS) $(AFLAGS) -o $@ $< 

#linking:
$(PRG).elf: $(OBJ)
	$(LD) $(CFLAGS) $(LDFLAGS) -o $@ $^ $(LIBS)

$(LIB_DIR)/lib%.a: 
	$(MAKE) -C $@

# dependency:
dcc_receiver.o: uart.h 
uart.c: uart.h

clean:
	rm -rf $(OBJ) $(PRG).elf 
	rm -rf *.lst *.map $(EXTRA_CLEAN_FILES)

lst: $(PRG).lst

%.lst: %.elf
	$(OBJDUMP) -h -S $< > $@

# Rules for building the .text rom images
hex: $(PRG).hex

%.hex: %.elf
#	$(OBJCOPY) -j .text -O ihex $< $@
	$(OBJCOPY) -j .text -j .data -O ihex $< $@


bin: $(PRG).bin

%.bin: %.elf
	$(OBJCOPY) -j .text -O bin $< $@
#	$(OBJCOPY) -j .text -j .data -O ihex $< $@


# Rules for building the .eeprom rom images
ehex: $(PRG)_eeprom.hex

%_eeprom.hex: %.elf
	$(OBJCOPY) -j .eeprom --change-section-lma .eeprom=0 -O ihex $< $@ || { echo empty $@ not generated; exit 0; }

# Rules for Uploading to the Arduino board:
upload: all
	avrdude -p $(CHIP) -c $(PROGRAMMER) -P $(DEVICE) -Uflash:w:$(PRG).hex

upload2: all
	avrdude -p $(CHIP) -c $(PROGRAMMER) -P /dev/ttyACM1 -Uflash:w:$(PRG).hex
