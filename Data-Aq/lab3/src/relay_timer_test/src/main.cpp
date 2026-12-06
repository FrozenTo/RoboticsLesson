// Lab 3: dry bench relay pulse test. Arduino-ESP32 2.x timer API.
// GPIO2 = Grove yellow / relay DIN. Active HIGH. No automatic pulses.
#include <Arduino.h>
#include <soc/gpio_reg.h>
#include <soc/soc.h>
#include <stdlib.h>
#include <string.h>

constexpr uint8_t RELAY = 2;
hw_timer_t *pulseTimer = nullptr;
volatile bool running = false;
volatile bool finished = false;
char line[48];
size_t used = 0;
bool overflow = false;

void IRAM_ATTR endPulse() {
  REG_WRITE(GPIO_OUT_W1TC_REG, 1UL << RELAY);
  running = false;
  finished = true;
}

void stopPulse() {
  digitalWrite(RELAY, LOW);
  timerAlarmDisable(pulseTimer);
  timerStop(pulseTimer);
  running = false;
  finished = false;
}

void command(char *s) {
  if (strcmp(s, "STOP") == 0) {
    stopPulse();
    Serial.println("STOPPED");
    return;
  }
  if (strcmp(s, "STATUS") == 0) {
    Serial.println(running ? "RELAY ON" : "RELAY OFF");
    return;
  }
  if (strncmp(s, "PULSE ", 6) != 0) {
    Serial.println("Use PULSE <50..3000 ms>, STATUS or STOP");
    return;
  }
  char *end = nullptr;
  long ms = strtol(s + 6, &end, 10);
  if (end == s + 6 || *end != '\0' || ms < 50 || ms > 3000) {
    Serial.println("ERR: pulse range 50..3000 ms");
    return;
  }
  if (running) {
    Serial.println("ERR: busy");
    return;
  }
  timerStop(pulseTimer);
  timerAlarmDisable(pulseTimer);
  timerWrite(pulseTimer, 0);
  timerAlarmWrite(pulseTimer, uint64_t(ms) * 1000ULL, false);
  finished = false;
  running = true;
  timerAlarmEnable(pulseTimer);
  digitalWrite(RELAY, HIGH);
  timerStart(pulseTimer);
  Serial.printf("PULSE_START,%ld\n", ms);
}

void setup() {
  digitalWrite(RELAY, LOW);
  pinMode(RELAY, OUTPUT);
  digitalWrite(RELAY, LOW);
  Serial.begin(230400);
  pulseTimer = timerBegin(0, 80, true); // 1 us tick at 80 MHz APB
  if (!pulseTimer) {
    Serial.println("ERR: timer unavailable; relay disabled");
    return;
  }
  timerStop(pulseTimer);
  timerAttachInterrupt(pulseTimer, &endPulse, true);
  Serial.println("READY: dry relay test; PULSE 200 / STATUS / STOP");
}

void loop() {
  if (!pulseTimer) { delay(100); return; }
  if (finished) {
    finished = false;
    Serial.println("PULSE_END");
  }
  while (Serial.available()) {
    char c = char(Serial.read());
    if (c == '\r' || c == '\n') {
      if (!overflow && used) { line[used] = '\0'; command(line); }
      used = 0; overflow = false;
    } else if (!overflow) {
      if (used < sizeof(line) - 1) line[used++] = c;
      else overflow = true;
    }
  }
  delay(1);
}
