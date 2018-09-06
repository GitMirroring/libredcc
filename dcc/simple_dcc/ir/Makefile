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


PRG = ir
OBJ = $(PRG).o irremote/irRecv.o irremote/IRremote.o #../avr/dcc_encoder_hw.o ../share/dcc_encoder_core.o
OBJ += irremote/ir_Aiwa.o irremote/ir_NEC.o irremote/ir_Denon.o irremote/ir_Dish.o irremote/ir_JVC.o irremote/ir_Lego_PF.o  irremote/ir_LG.o irremote/ir_Mitsubishi.o irremote/ir_NEC.o irremote/ir_Panasonic.o irremote/irPronto.o irremote/ir_RC5_RC6.o irremote/ir_Samsung.o irremote/ir_Sanyo.o  irremote/ir_Sony.o irremote/ir_Whynter.o irremote/irSend.o

OBJ += display/TM1637Display.o
#irremote/ir_Sharp.o
#ir_Template.o





LIBS = -ldcc -luart -lacm

OPTIMIZE = -O2

ifeq ($(MCU_TARGET), atmega32u4)
FEATURES = -u acm_init
else
FEATURES = -u uart_init -u stdio_init #-u lok
endif

DEFS = -D F_CPU=$(F_CPU) -U DEBUG -D PLAIN=1 -D FAULT=1 # -D MOTOR_SHIELD # #-D L620x=1 #-D PLAIN=1 # -D XDUINO_SHIELD=1 #
INCLUDE_DIRS = -I ../../include -I ../../../include -I ../ -I irremote -I display
LIB_DIRS = -L ../../lib/$(ARCH)/$(MCU_TARGET) -L ../../../lib/$(ARCH)/$(MCU_TARGET) -L ../../../lib/acm/

CXX = avr-g++
CC = avr-gcc
AS = avr-gcc

CFLAGS = -std=gnu++14 -g -Wall $(OPTIMIZE) -mmcu=$(MCU_TARGET) $(DEFS) $(INCLUDE_DIRS) # -fno-jump-tables -
CXXFLAGS = $(CFLAGS) -fno-threadsafe-statics 
#CXXFLAGS = $(CFLAGS) -fno-threadsafe-statics -fexceptions

LDFLAGS = -g -Wall $(OPTIMIZE) -mmcu=$(MCU_TARGET) $(FEATURES) $(LIB_DIRS) 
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
	$(CC) $(CFLAGS) $(LDFLAGS) -o $@ $^ $(LIBS)

$(LIB_DIR)/lib%.a: 
	$(MAKE) -C $@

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
