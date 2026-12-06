// Lab 3: dry bench relay pulse test. Arduino-ESP32 2.x timer API.
// GPIO2 = Grove yellow / relay DIN. GPIO6 = synchronous scope reference.
// Both outputs use the same GPIO register write. Active HIGH.
#include <Arduino.h>
#include <soc/gpio_reg.h>
#include <soc/soc.h>
#include <stdlib.h>
#include <string.h>

constexpr uint8_t RELAY = 2;
constexpr uint8_t SCOPE_REF = 6;
constexpr uint32_t OUTPUT_MASK = (1UL << RELAY) | (1UL << SCOPE_REF);
hw_timer_t *pulseTimer = nullptr;
volatile bool running = false;
volatile bool finished = false;
char line[48];
size_t used = 0;
bool overflow = false;

void IRAM_ATTR endPulse() {
  REG_WRITE(GPIO_OUT_W1TC_REG, OUTPUT_MASK);
  running = false;
  finished = true;
}

void stopPulse() {
  REG_WRITE(GPIO_OUT_W1TC_REG, OUTPUT_MASK);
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
  REG_WRITE(GPIO_OUT_W1TS_REG, OUTPUT_MASK);
  timerStart(pulseTimer);
  Serial.printf("PULSE_START,%ld\n", ms);
}

void setup() {
  REG_WRITE(GPIO_OUT_W1TC_REG, OUTPUT_MASK);
  pinMode(RELAY, OUTPUT);
  pinMode(SCOPE_REF, OUTPUT);
  REG_WRITE(GPIO_OUT_W1TC_REG, OUTPUT_MASK);
  Serial.begin(230400);
  pulseTimer = timerBegin(0, 80, true); // 1 us tick at 80 MHz APB
  if (!pulseTimer) {
    Serial.println("ERR: timer unavailable; relay disabled");
    return;
  }
  timerStop(pulseTimer);
  timerAttachInterrupt(pulseTimer, &endPulse, true);
  Serial.println("READY: GPIO2 relay + GPIO6 scope reference; PULSE 200 / STATUS / STOP");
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
