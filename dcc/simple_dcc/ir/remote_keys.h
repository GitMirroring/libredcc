#ifndef REMOTE_KEYS_H
#define REMOTE_KEYS_H


#define NEC_CAR 
//#define HASH_CAR 

// code definitions for Car remote controle 
#ifdef NEC_CAR

#define KEY_REPEAT 0xFFFFFFFF

#define KEY_1 0xFF30CF
#define KEY_2 0xFF18E7
#define KEY_3 0xFF7A85
#define KEY_4 0xff10ef
#define KEY_5 0xff38c7
#define KEY_6 0xff5aa5
#define KEY_7 0xff42bd
#define KEY_8 0xff4ab5
#define KEY_9 0xff52ad

#define KEY_0 0xff6897
#define KEY_100 0xff9867
#define KEY_200 0xffb04f

#define KEY_CH_MINUS 0xffa25d
#define KEY_CH 0xFF629D
#define KEY_CH_PLUS 0xffe21d

#define KEY_PREV 0xff22dd
#define KEY_NEXT 0xff02fd
#define KEY_PLAY 0xffc23d

#define KEY_MINUS 0xffe01f
#define KEY_PLUS 0xffa857
#define KEY_EQ 0xff906f

#elif defined HASH_CAR

#define KEY_1 0x9716be3f
#define KEY_2 0x3d9ae3f7
#define KEY_3 0x6182021b
#define KEY_4 0x8c22657b
#define KEY_5 0x488f3cbb
#define KEY_6 0x449e79f
#define KEY_7 0x32c6fdf7
#define KEY_8 0x1bc0157b
#define KEY_9 0x3ec3fc1b

#define KEY_0 0xc101e57b
#define KEY_100 0x97483bfb
#define KEY_200 0xf0c41643

#define KEY_CH_MINUS 0xe318261b
#define KEY_CH 0x511dbb
#define KEY_CH_PLUS 0xee886d7f

#define KEY_PREV 0x52a3d41f
#define KEY_NEXT 0xd7e84b1b
#define KEY_PLAY 0x20fe4dbb

#define KEY_MINUS 0xf076c13b
#define KEY_PLUS 0xa3c8eddb
#define KEY_EQ 0xe5cfbd7f

#endif
#endif
