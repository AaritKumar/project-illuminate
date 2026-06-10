#include "FastLED.h"
#include "lights.h"
#include "tests.h"
#include "project.h"

CRGB leds[NUM_LEDS+1];

void setup() {
  Serial.begin(9600);
  FastLED.addLeds<LED_TYPE, LED_PIN, RGB>(leds, NUM_LEDS).setCorrection(TypicalLEDStrip);
  FastLED.setBrightness(BRIGHTNESS);
  leds_init();

  for(int i = 0; i < 8; i++) {
    pulseout();
    pulsein();
  }
}

void loop() {
  if (Serial.available() > 0) {
    char cmd = Serial.read();

    if (cmd == 'r') { 
        right();
    }
    else if (cmd == 'l') { 
        left();
    }
    else if (cmd == 'lr') { 
        left_right(); 
    }
    else if (cmd == 'rl') { 
        right_left(); 
    }
    else if (cmd == 'd') { 
        downmove();
    }
    else if (cmd == 'u') { 
        upmove(); 
    }
    FastLED.delay(424.7);  
  }
}