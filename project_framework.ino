#include "FastLED.h"
#include "lights.h"
#include "project.h"


CRGB leds[NUM_LEDS+1];


void setup() {
  Serial.begin(9600);
  FastLED.addLeds<LED_TYPE, LED_PIN, RGB>(leds, NUM_LEDS).setCorrection(TypicalLEDStrip);
  FastLED.setBrightness(BRIGHTNESS);
  leds_init();
}




void loop() {
  if (Serial.available() > 0) {
    char cmd = Serial.read();
    if (cmd == 'r') {
        right();
        FastLED.delay(424.7);
    }
    else if (cmd == 'l') {
        left();
        FastLED.delay(424.7);
    }
    else if (cmd == 'L') {
        left_right();
        FastLED.delay(424.7);
    }
    else if (cmd == 'R') {
        right_left();
        FastLED.delay(424.7);
    }
    else if (cmd == 'd') {
        downmove();
        FastLED.delay(424.7);  
    }
    else if (cmd == 'u') {
        upmove();
        FastLED.delay(424.7);  
    }
    else if (cmd == 'D') {
        downhands();
        FastLED.delay(136.6);  
        downhands_p2();
        FastLED.delay(136.6);  
        downhands_p3();
        FastLED.delay(136.6);  
    }
    else if (cmd == 'U') {
        uphands();
        FastLED.delay(136.6);  
        uphands_p2();
        FastLED.delay(136.6);  
        uphands_p3();
        FastLED.delay(136.6);  
    }
    else if (cmd == 'c') {
        left_right_dancing();
        FastLED.delay(136.6);  
        left_right_dancing_p2();
        FastLED.delay(136.6);  
        left_right_dancing_p3();
        FastLED.delay(136.6);  
    }
    else if (cmd == 'h') {
        right_left_dancing();
        FastLED.delay(136.6);  
        right_left_dancing_p2();
        FastLED.delay(136.6);  
        right_left_dancing_p3();
        FastLED.delay(136.6);  
    }


  }
}