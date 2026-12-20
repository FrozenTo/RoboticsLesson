// Lab 3: two-relay dry bench test. Arduino-ESP32 2.x timer API.
// GPIO2 = solenoid relay; GPIO6 = synchronous solenoid scope reference.
// GPIO7 = UV driver power relay. All relay signals active HIGH.
// One hardware timer, mutually exclusive pulses; no latched ON commands.
#include <Arduino.h>
#include <soc/gpio_reg.h>
#include <soc/soc.h>
#include <ctype.h>
#include <stdlib.h>
#include <string.h>

constexpr uint8_t RELAY = 2;
constexpr uint8_t SCOPE_REF = 6;
constexpr uint8_t UV_RELAY = 7;
constexpr uint32_t VALVE_MASK = (1UL << RELAY) | (1UL << SCOPE_REF);
constexpr uint32_t UV_MASK = 1UL << UV_RELAY;
constexpr uint32_t OUTPUT_MASK = VALVE_MASK | UV_MASK;
constexpr long MIN_MS = 50;
constexpr long MAX_VALVE_MS = 3000;
constexpr long MAX_UV_MS = 1000; // initial unloaded relay-test cap, not a curing recipe

enum Channel : uint8_t { NONE, VALVE, UV };
hw_timer_t *pulseTimer = nullptr;
portMUX_TYPE pulseMux = portMUX_INITIALIZER_UNLOCKED;
volatile Channel active = NONE;
volatile Channel completed = NONE;
char line[48];
size_t used = 0;
bool overflow = false;

void IRAM_ATTR endPulse() {
  portENTER_CRITICAL_ISR(&pulseMux);
  REG_WRITE(GPIO_OUT_W1TC_REG, OUTPUT_MASK);
  if (active != NONE) completed = active;
  active = NONE;
  portEXIT_CRITICAL_ISR(&pulseMux);
}

void reportFinished() {
  portENTER_CRITICAL(&pulseMux);
  Channel done = completed;
  completed = NONE;
  portEXIT_CRITICAL(&pulseMux);
  if (done == VALVE) Serial.println("PULSE_END");
  else if (done == UV) Serial.println("UV_END");
}

void stopPulse() {
  portENTER_CRITICAL(&pulseMux);
  REG_WRITE(GPIO_OUT_W1TC_REG, OUTPUT_MASK);
  active = NONE;
  completed = NONE;
  portEXIT_CRITICAL(&pulseMux);
  timerAlarmDisable(pulseTimer);
  timerStop(pulseTimer);
}

Channel currentChannel() {
  portENTER_CRITICAL(&pulseMux);
  Channel current = active;
  portEXIT_CRITICAL(&pulseMux);
  return current;
}

void startPulse(Channel channel, long ms) {
  if (currentChannel() != NONE) {
    Serial.println("ERR: busy");
    return;
  }
  timerStop(pulseTimer);
  timerAlarmDisable(pulseTimer);
  timerWrite(pulseTimer, 0);
  timerAlarmWrite(pulseTimer, uint64_t(ms) * 1000ULL, false);
  reportFinished();
  portENTER_CRITICAL(&pulseMux);
  REG_WRITE(GPIO_OUT_W1TC_REG, OUTPUT_MASK);
  active = channel;
  portEXIT_CRITICAL(&pulseMux);
  // Start the cutoff timer before energizing a relay. If it has already
  // expired by the time the task resumes, do not set the output HIGH.
  timerAlarmEnable(pulseTimer);
  timerStart(pulseTimer);
  portENTER_CRITICAL(&pulseMux);
  bool started = active == channel;
  if (started) REG_WRITE(GPIO_OUT_W1TS_REG, channel == VALVE ? VALVE_MASK : UV_MASK);
  portEXIT_CRITICAL(&pulseMux);
  if (started) Serial.printf(channel == VALVE ? "PULSE_START,%ld\n" : "UV_START,%ld\n", ms);
  else Serial.println("ERR: pulse expired before output enabled");
}

void command(char *s) {
  // Support lowercase typing as well as the original uppercase protocol.
  while (*s && isspace(static_cast<unsigned char>(*s))) ++s;
  for (char *p = s; *p; ++p) *p = toupper(static_cast<unsigned char>(*p));
  size_t len = strlen(s);
  while (len && isspace(static_cast<unsigned char>(s[len - 1]))) s[--len] = '\0';
  if (!len) return;
  if (strcmp(s, "STOP") == 0) {
    stopPulse();
    Serial.println("STOPPED");
    return;
  }
  if (strcmp(s, "STATUS") == 0) {
    Channel current = currentChannel();
    Serial.println(current == VALVE ? "RELAY ON" : "RELAY OFF");
    Serial.println(current == UV ? "UV ON" : "UV OFF");
    return;
  }
  Channel channel;
  char *arg;
  long maxMs;
  if (strncmp(s, "PULSE ", 6) == 0) {
    channel = VALVE; arg = s + 6; maxMs = MAX_VALVE_MS;
  } else if (strncmp(s, "UV ", 3) == 0) {
    channel = UV; arg = s + 3; maxMs = MAX_UV_MS;
  } else {
    Serial.println("Use PULSE <50..3000 ms>, UV <50..1000 ms>, STATUS or STOP");
    return;
  }
  char *end = nullptr;
  long ms = strtol(arg, &end, 10);
  if (end == arg || *end != '\0' || ms < MIN_MS || ms > maxMs) {
    Serial.printf("ERR: pulse range %ld..%ld ms\n", MIN_MS, maxMs);
    return;
  }
  startPulse(channel, ms);
}

void setup() {
  REG_WRITE(GPIO_OUT_W1TC_REG, OUTPUT_MASK);
  pinMode(RELAY, OUTPUT);
  pinMode(SCOPE_REF, OUTPUT);
  pinMode(UV_RELAY, OUTPUT);
  REG_WRITE(GPIO_OUT_W1TC_REG, OUTPUT_MASK);
  Serial.begin(230400);
  pulseTimer = timerBegin(0, 80, true); // 1 us tick at 80 MHz APB
  if (!pulseTimer) {
    Serial.println("ERR: timer unavailable; both relays disabled");
    return;
  }
  timerStop(pulseTimer);
  timerAttachInterrupt(pulseTimer, &endPulse, true);
  Serial.println("READY: GPIO2 valve + GPIO6 scope; GPIO7 UV; PULSE / UV / STATUS / STOP");
}

void loop() {
  if (!pulseTimer) { delay(100); return; }
  reportFinished();
  while (Serial.available()) {
    char c = char(Serial.read());
    if (c == '\r' || c == '\n') {
      if (!overflow && used) { line[used] = '\0'; command(line); }
      used = 0; overflow = false;
      reportFinished();
    } else if (!overflow) {
      if (used < sizeof(line) - 1) line[used++] = c;
      else overflow = true;
    }
  }
  delay(1);
}
