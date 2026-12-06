#include <Arduino.h>
#include <ArduinoJson.h>
#include <HTTPClient.h>
#include <M5Unified.h>
#include <Preferences.h>
#include <WebServer.h>
#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <esp_timer.h>
#include <algorithm>
#include <cmath>
#include <cstring>

#ifndef SENSOR_PIN
#define SENSOR_PIN 5
#endif
#ifndef SENSOR_VS
#define SENSOR_VS 5.06f
#endif
#ifndef VALVE_PIN
#define VALVE_PIN 2
#endif
#ifndef UV_LED_PIN
#define UV_LED_PIN 1
#endif

namespace {

constexpr uint32_t kSerialBaud = 115200;
constexpr float kTransferOffset = 0.04f;
constexpr float kTransferSensitivity = 0.0012858f;
constexpr uint32_t kStationJobTimeoutMs = 90000;
constexpr uint32_t kMaxImageDownloadBytes = 256 * 1024;
constexpr uint32_t kValveHardCapMs = 5000;
constexpr uint32_t kUvHardCapMs = 30000;

inline uint32_t clampU32(uint32_t v, uint32_t lo, uint32_t hi) {
  return v < lo ? lo : (v > hi ? hi : v);
}

// Let's Encrypt ISRG Root X1 (valid until 2035)
const char *kIsrgRootX1 = R"PEM(
-----BEGIN CERTIFICATE-----
MIIFazCCA1OgAwIBAgIRAIIQz7DSQONZRGPgu2OCiwAwDQYJKoZIhvcNAQELBQAw
TzELMAkGA1UEBhMCVVMxKTAnBgNVBAoTIEludGVybmV0IFNlY3VyaXR5IFJlc2Vh
cmNoIEdyb3VwMRUwEwYDVQQDEwxJU1JHIFJvb3QgWDEwHhcNMTUwNjA0MTEwNDM4
WhcNMzUwNjA0MTEwNDM4WjBPMQswCQYDVQQGEwJVUzEpMCcGA1UEChMgSW50ZXJu
ZXQgU2VjdXJpdHkgUmVzZWFyY2ggR3JvdXAxFTATBgNVBAMTDElTUkcgUm9vdCBY
MTCCAiIwDQYJKoZIhvcNAQEBBQADggIPADCCAgoCggIBAK3oJHP0FDfzm54rVygc
h77ct984kIxuPOZXoHj3dcKi/vVqbvYATyjb3miGbESTtrFj/RQSa78f0uoxmyF+
0TM8ukj13Xnfs7j/EvEhmkvBioZxaUpmZmyPfjxwv60pIgbz5MDmgK7iS4+3mX6U
A5/TR5d8mUgjU+g4rk8Kb4Mu0UlXjIB0ttov0DiNewNwIRt18jA8+o+u3dpjq+sW
T8KOEUt+zwvo/7V3LvSye0rgTBIlDHCNAymg4VMk7BPZ7hm/ELNKjD+Jo2FR3qyH
B5T0Y3HsLuJvW5iB4YlcNHlsdu87kGJ55tukmi8mxdAQ4Q7e2RCOFvu396j3x+UC
B5iPNgiV5+I3lg02dZ77DnKxHZu8A/lJBdiB3QW0KtZB6awBdpUKD9jf1b0SHzUv
KBds0pjBqAlkd25HN7rOrFleaJ1/ctaJxQZBKT5ZPt0m9STJEadao0xAH0ahmbWn
OlFuhjuefXKnEgV4We0+UXgVCwOPjdAvBbI+e0ocS3MFEvzG6uBQE3xDk3SzynTn
jh8BCNAw1FtxNrQHusEwMFxIt4I7mKZ9YIqioymCzLq9gwQbooMDQaHWBfEbwrbw
qHyGO0aoSCqI3Haadr8faqU9GY/rOPNk3sgrDQoo//fb4hVC1CLQJ13hef4Y53CI
rU7m2Ys6xt0nUW7/vGT1M0NPAgMBAAGjQjBAMA4GA1UdDwEB/wQEAwIBBjAPBgNV
HRMBAf8EBTADAQH/MB0GA1UdDgQWBBR5tFnme7bl5AFzgAiIyBpY9umbbjANBgkq
hkiG9w0BAQsFAAOCAgEAVR9YqbyyqFDQDLHYGmkgJykIrGF1XIpu+ILlaS/V9lZL
ubhzEFnTIZd+50xx+7LSYK05qAvqFyFWhfFQDlnrzuBZ6brJFe+GnY+EgPbk6ZGQ
3BebYhtF8GaV0nxvwuo77x/Py9auJ/GpsMiu/X1+mvoiBOv/2X/qkSsisRcOj/KK
NFtY2PwByVS5uCbMiogziUwthDyC3+6WVwW6LLv3xLfHTjuCvjHIInNzktHCgKQ5
ORAzI4JMPJ+GslWYHb4phowim57iaztXOoJwTdwJx4nLCgdNbOhdjsnvzqvHu7Ur
TkXWStAmzOVyyghqpZXjFaH3pO3JLF+l+/+sKAIuvtd7u+Nxe5AW0wdeRlN8NwdC
jNPElpzVmbUq4JUagEiuTDkHzsxHpFKVK7q4+63SM1N95R1NbdWhscdCb+ZAJzVc
oyi3B43njTOQ5yOf+1CceWxG1bQVs5ZufpsMljq4Ui0/1lvh+wjChP4kqKOJ2qxq
4RgqsahDYVvTH9w7jXbyLeiNdd8XM2w9U/t7y0Ff/9yi0GE44Za4rF2LN9d11TPA
mRGunUHBcnWEvgJBQl9nJEiU0Zsnvgc/ubhPgXRR4Xq37Z0j4r7g1SgEEzwxA57d
emyPxgcYxn/eR44/KJ4EBs+lVDR3veyJm+kXQ99b21/+jh5Xos1AnX5iItreGCc=
-----END CERTIFICATE-----
)PEM";

WebServer webServer(80);
esp_timer_handle_t valveTimer = nullptr;
esp_timer_handle_t uvTimer = nullptr;

volatile bool valveActive = false;
volatile bool uvActive = false;

// Lab 1 character state
char currentCharacter = 'A';
char currentLetter = 'A';
char currentDigit = '0';
bool numericMode = false;
bool longPressHandled = false;

// Settings stored in NVS (Preferences) — zero secrets hardcoded in git
String wifiSsid = "";
String wifiPass = "";
String apPass = "";
String webPass = "";
String serverUrl = "https://narva3.roboarena.org";
String atomApiKey = "";
String deviceName = "team-atom";
uint32_t pollIntervalSec = 5;

// Pressure calibration (Data-Aq Lab 2: ~1.341 effective gain with 8.5k pot wiper)
bool useOpamp = false;
float sensorVs = SENSOR_VS;
float opampRf = 37.0f;
float opampRg = 108.5f;
float opampVref = 0.467f;
float ambientBaselineKpa = 101.3f;

// Lab 3 Solenoid Valve & UV LED settings (timed by ESP32 hardware timers!)
uint32_t valvePulseMs = 200;
uint32_t valveMaxMs = 2000;
uint32_t uvBurnMs = 3000;
uint32_t uvMaxMs = 15000;

// Runtime state
String robotState = "ready";
bool serverReachable = false;
String lastPollSummary = "Not polled yet";
uint32_t lastPollMs = 0;
uint32_t currentBackoffMs = 0;
bool showingImage = false;

// Active job forwarded to station (NK-009)
bool activeStationJob = false;
int activeJobId = 0;
String activeJobType = "";
String activeJobArg = "";
uint32_t activeJobStartMs = 0;

// Buffered result (survives temporary WiFi drop)
bool hasPendingResult = false;
int pendingResultId = 0;
String pendingResultStatus = "";
String pendingResultWhy = "";

// --- Hardware-timer callbacks (independent of main loop / WiFi / browser) ---
void onValveTimerOff(void *) {
  digitalWrite(VALVE_PIN, LOW);
  valveActive = false;
}

void onUvTimerOff(void *) {
  digitalWrite(UV_LED_PIN, LOW);
  uvActive = false;
}

void initHardwareTimers() {
  pinMode(VALVE_PIN, OUTPUT);
  digitalWrite(VALVE_PIN, LOW);
  pinMode(UV_LED_PIN, OUTPUT);
  digitalWrite(UV_LED_PIN, LOW);

  esp_timer_create_args_t vArgs = {};
  vArgs.callback = &onValveTimerOff;
  vArgs.name = "valve_off";
  esp_timer_create(&vArgs, &valveTimer);

  esp_timer_create_args_t uArgs = {};
  uArgs.callback = &onUvTimerOff;
  uArgs.name = "uv_off";
  esp_timer_create(&uArgs, &uvTimer);
}

void stopOutputsNow() {
  if (valveTimer) esp_timer_stop(valveTimer);
  if (uvTimer) esp_timer_stop(uvTimer);
  digitalWrite(VALVE_PIN, LOW);
  digitalWrite(UV_LED_PIN, LOW);
  valveActive = false;
  uvActive = false;
}

bool triggerValvePulse(uint32_t ms, String &err) {
  const uint32_t limit = std::min(valveMaxMs, kValveHardCapMs);
  if (ms < 10 || ms > limit) {
    err = "Valve pulse must be 10.." + String(limit) + " ms";
    return false;
  }
  esp_timer_stop(valveTimer);
  valveActive = true;
  digitalWrite(VALVE_PIN, HIGH);
  esp_timer_start_once(valveTimer, static_cast<uint64_t>(ms) * 1000ULL);
  Serial.printf("VALVE_PULSE ms=%lu pin=%d\n", static_cast<unsigned long>(ms), VALVE_PIN);
  return true;
}

bool triggerUvBurn(uint32_t ms, String &err) {
  const uint32_t limit = std::min(uvMaxMs, kUvHardCapMs);
  if (ms < 50 || ms > limit) {
    err = "UV burn must be 50.." + String(limit) + " ms";
    return false;
  }
  esp_timer_stop(uvTimer);
  uvActive = true;
  digitalWrite(UV_LED_PIN, HIGH);
  esp_timer_start_once(uvTimer, static_cast<uint64_t>(ms) * 1000ULL);
  Serial.printf("UV_BURN ms=%lu pin=%d (auto-off armed)\n", static_cast<unsigned long>(ms), UV_LED_PIN);
  return true;
}

struct SensorReading {
  int rawAdc;
  int millivolts;
  float absKpa;
  float gaugeKpa;
};

SensorReading readSensorNow() {
  int adcSum = 0;
  int mvSum = 0;
  constexpr int kN = 8;
  for (int i = 0; i < kN; ++i) {
    adcSum += analogRead(SENSOR_PIN);
    mvSum += analogReadMilliVolts(SENSOR_PIN);
    delay(2);
  }
  const int rawAdc = adcSum / kN;
  const int mv = mvSum / kN;
  const float vMeas = mv / 1000.0f;
  float vIn = vMeas;
  if (useOpamp && opampRg > 0.001f) {
    const float ratio = opampRf / opampRg;
    vIn = (vMeas + ratio * opampVref) / (1.0f + ratio);
  }
  const float absKpa = (vIn / sensorVs - kTransferOffset) / kTransferSensitivity;
  const float gaugeKpa = absKpa - ambientBaselineKpa;
  return {rawAdc, mv, absKpa, gaugeKpa};
}

void calibrateBaseline() {
  float sum = 0.0f;
  for (int i = 0; i < 20; ++i) {
    sum += readSensorNow().absKpa;
    delay(10);
  }
  ambientBaselineKpa = sum / 20.0f;
  Preferences prefs;
  if (prefs.begin("atom-lab2", false)) {
    prefs.putFloat("ambient", ambientBaselineKpa);
    prefs.end();
  }
}

String deviceDefaultPassword() {
  uint64_t mac = ESP.getEfuseMac();
  char buf[20];
  snprintf(buf, sizeof(buf), "atom-%06llx", (unsigned long long)(mac & 0xFFFFFFULL));
  return String(buf);
}

void loadSettings() {
  Preferences p1;
  if (p1.begin("atom-screen", true)) {
    numericMode = p1.getBool("numeric", false);
    const uint8_t l = p1.getUChar("letter", 'A');
    const uint8_t d = p1.getUChar("digit", '0');
    p1.end();
    currentLetter = (l >= 'A' && l <= 'Z') ? static_cast<char>(l) : 'A';
    currentDigit = (d >= '0' && d <= '9') ? static_cast<char>(d) : '0';
  }
  currentCharacter = numericMode ? currentDigit : currentLetter;

  const String defPass = deviceDefaultPassword();
  Preferences p2;
  if (p2.begin("atom-lab2", true)) {
    wifiSsid = p2.getString("ssid", "");
    wifiPass = p2.getString("wpass", "");
    apPass = p2.getString("appass", defPass);
    webPass = p2.getString("webpass", defPass);
    serverUrl = p2.getString("url", "https://narva3.roboarena.org");
    atomApiKey = p2.getString("apikey", "");
    deviceName = p2.getString("dev", "team-atom");
    pollIntervalSec = p2.getUInt("poll", 5);
    useOpamp = p2.getBool("opamp", false);
    sensorVs = p2.getFloat("vs", SENSOR_VS);
    opampRf = p2.getFloat("rf", 37.0f);
    opampRg = p2.getFloat("rg", 108.5f);
    opampVref = p2.getFloat("vref", 0.467f);
    ambientBaselineKpa = p2.getFloat("ambient", 101.3f);
    valvePulseMs = p2.getUInt("v_ms", 200);
    valveMaxMs = p2.getUInt("v_max", 2000);
    uvBurnMs = p2.getUInt("uv_ms", 3000);
    uvMaxMs = p2.getUInt("uv_max", 15000);
    p2.end();
  } else {
    apPass = defPass;
    webPass = defPass;
  }
  if (apPass.length() < 8) apPass = defPass;
  if (webPass.length() < 4) webPass = defPass;
  pollIntervalSec = clampU32(pollIntervalSec, 1, 60);
  valveMaxMs = clampU32(valveMaxMs, 50, kValveHardCapMs);
  valvePulseMs = clampU32(valvePulseMs, 10, valveMaxMs);
  uvMaxMs = clampU32(uvMaxMs, 100, kUvHardCapMs);
  uvBurnMs = clampU32(uvBurnMs, 50, uvMaxMs);
}

void saveSettings() {
  Preferences p2;
  if (p2.begin("atom-lab2", false)) {
    p2.putString("ssid", wifiSsid);
    p2.putString("wpass", wifiPass);
    p2.putString("appass", apPass);
    p2.putString("webpass", webPass);
    p2.putString("url", serverUrl);
    p2.putString("apikey", atomApiKey);
    p2.putString("dev", deviceName);
    p2.putUInt("poll", pollIntervalSec);
    p2.putBool("opamp", useOpamp);
    p2.putFloat("vs", sensorVs);
    p2.putFloat("rf", opampRf);
    p2.putFloat("rg", opampRg);
    p2.putFloat("vref", opampVref);
    p2.putFloat("ambient", ambientBaselineKpa);
    p2.putUInt("v_ms", valvePulseMs);
    p2.putUInt("v_max", valveMaxMs);
    p2.putUInt("uv_ms", uvBurnMs);
    p2.putUInt("uv_max", uvMaxMs);
    p2.end();
  }
}

void saveCurrentSelection() {
  Preferences p1;
  if (p1.begin("atom-screen", false)) {
    p1.putBool("numeric", numericMode);
    p1.putUChar("letter", static_cast<uint8_t>(currentLetter));
    p1.putUChar("digit", static_cast<uint8_t>(currentDigit));
    p1.end();
  }
}

void drawStatusScreen(const String &banner = "") {
  showingImage = false;
  M5.Display.fillScreen(TFT_BLACK);
  M5.Display.setTextDatum(top_left);
  M5.Display.setTextSize(1);

  if (uvActive) {
    M5.Display.setTextColor(TFT_MAGENTA);
    M5.Display.drawString("UV ON!", 4, 4);
  } else if (valveActive) {
    M5.Display.setTextColor(TFT_CYAN);
    M5.Display.drawString("VALVE", 4, 4);
  } else if (WiFi.status() == WL_CONNECTED && serverReachable) {
    M5.Display.setTextColor(TFT_GREEN);
    M5.Display.drawString("POST OK", 4, 4);
  } else if (WiFi.status() == WL_CONNECTED) {
    M5.Display.setTextColor(TFT_YELLOW);
    M5.Display.drawString("NO SRV", 4, 4);
  } else {
    M5.Display.setTextColor(TFT_RED);
    M5.Display.drawString("NO NET", 4, 4);
  }

  M5.Display.setTextColor(TFT_CYAN);
  M5.Display.setTextDatum(top_right);
  M5.Display.drawString(numericMode ? "123" : "ABC", M5.Display.width() - 4, 4);

  M5.Display.setTextDatum(middle_center);
  M5.Display.setTextColor(TFT_WHITE);
  if (banner.length() > 0) {
    M5.Display.setTextSize(2);
    M5.Display.drawString(banner, M5.Display.width() / 2, M5.Display.height() / 2);
  } else {
    M5.Display.setTextSize(6);
    M5.Display.drawString(String(currentCharacter), M5.Display.width() / 2,
                          M5.Display.height() / 2);
  }

  M5.Display.setTextDatum(bottom_center);
  M5.Display.setTextSize(1);
  M5.Display.setTextColor(TFT_LIGHTGREY);
  String ipStr = (WiFi.status() == WL_CONNECTED) ? WiFi.localIP().toString()
                                                 : WiFi.softAPIP().toString();
  M5.Display.drawString(ipStr, M5.Display.width() / 2, M5.Display.height() - 4);
}

void connectWifi() {
  WiFi.mode(WIFI_AP_STA);
  if (apPass.length() < 8) apPass = deviceDefaultPassword();
  WiFi.softAP("AtomS3R-Setup", apPass.c_str());

  if (wifiSsid.length() > 0) {
    WiFi.begin(wifiSsid.c_str(), wifiPass.c_str());
    const uint32_t start = millis();
    while (WiFi.status() != WL_CONNECTED && millis() - start < 8000) delay(200);
    if (WiFi.status() == WL_CONNECTED) {
      Serial.printf("WIFI_OK IP=%s\n", WiFi.localIP().toString().c_str());
    } else {
      Serial.println("WIFI_FAIL (AP AtomS3R-Setup at 192.168.4.1)");
    }
  }
  drawStatusScreen();
}

bool postResultToServer(int msgId, const String &result, const String &why) {
  if (WiFi.status() != WL_CONNECTED || serverUrl.isEmpty() || atomApiKey.isEmpty()) return false;
  WiFiClientSecure client;
  client.setCACert(kIsrgRootX1);
  HTTPClient http;
  if (!http.begin(client, serverUrl + "/api/atom/result")) return false;
  http.setTimeout(8000);
  http.addHeader("Content-Type", "application/json");
  http.addHeader("X-Atom-Key", atomApiKey);
  JsonDocument doc;
  doc["msg"] = msgId;
  doc["result"] = result;
  doc["why"] = why;
  String payload;
  serializeJson(doc, payload);
  const int code = http.POST(payload);
  http.end();
  if (code >= 200 && code < 300) {
    serverReachable = true;
    return true;
  }
  return false;
}

void queueResult(int msgId, const String &result, const String &why) {
  if (!postResultToServer(msgId, result, why)) {
    hasPendingResult = true;
    pendingResultId = msgId;
    pendingResultStatus = result;
    pendingResultWhy = why;
  }
}

bool handleImageJob(const String &filename) {
  if (WiFi.status() != WL_CONNECTED) return false;
  WiFiClientSecure client;
  client.setCACert(kIsrgRootX1);
  HTTPClient http;
  if (!http.begin(client, serverUrl + "/api/atom/image/" + filename)) return false;
  http.setTimeout(10000);
  http.addHeader("X-Atom-Key", atomApiKey);
  if (http.GET() != 200) {
    http.end();
    return false;
  }
  int len = http.getSize();
  if (len <= 0 || static_cast<uint32_t>(len) > kMaxImageDownloadBytes) {
    http.end();
    return false;
  }
  uint8_t *buf = static_cast<uint8_t *>(ps_malloc(len));
  if (!buf) buf = static_cast<uint8_t *>(malloc(len));
  if (!buf) {
    http.end();
    return false;
  }
  WiFiClient *stream = http.getStreamPtr();
  int got = 0;
  const uint32_t deadline = millis() + 8000;
  while (got < len && millis() < deadline) {
    int avail = stream->available();
    if (avail > 0) got += stream->readBytes(buf + got, min(avail, len - got));
    else delay(5);
  }
  http.end();
  if (got < len) {
    free(buf);
    return false;
  }
  M5.Display.fillScreen(TFT_BLACK);
  bool drawn = false;
  if (filename.endsWith(".png"))
    drawn = M5.Display.drawPng(buf, got, 0, 0, M5.Display.width(), M5.Display.height());
  else if (filename.endsWith(".jpg"))
    drawn = M5.Display.drawJpg(buf, got, 0, 0, M5.Display.width(), M5.Display.height());
  free(buf);
  if (!drawn) {
    drawStatusScreen("DEC ERR");
    return false;
  }
  showingImage = true;
  return true;
}

String performOnePoll(bool manualTest = false) {
  if (WiFi.status() != WL_CONNECTED) {
    serverReachable = false;
    lastPollSummary = "WiFi disconnected";
    if (!showingImage) drawStatusScreen();
    return "{\"ok\":false,\"error\":\"WiFi disconnected\"}";
  }
  if (serverUrl.isEmpty() || atomApiKey.isEmpty()) {
    lastPollSummary = "Server URL or API key missing";
    return "{\"ok\":false,\"error\":\"Not configured\"}";
  }
  if (hasPendingResult && postResultToServer(pendingResultId, pendingResultStatus, pendingResultWhy)) {
    hasPendingResult = false;
  }

  WiFiClientSecure client;
  client.setCACert(kIsrgRootX1);
  HTTPClient http;
  if (!http.begin(client, serverUrl + "/api/atom/poll")) {
    serverReachable = false;
    return "{\"ok\":false,\"error\":\"HTTP begin failed\"}";
  }
  http.setTimeout(8000);
  http.addHeader("Content-Type", "application/json");
  http.addHeader("X-Atom-Key", atomApiKey);

  const SensorReading sr = readSensorNow();
  JsonDocument req;
  req["device"] = deviceName;
  req["robot"] = activeStationJob ? "busy" : robotState;
  req["p"] = roundf(sr.gaugeKpa * 10.0f) / 10.0f;
  String reqBody;
  serializeJson(req, reqBody);

  const int code = http.POST(reqBody);
  String respBody = http.getString();
  http.end();

  if (code == 200) {
    serverReachable = true;
    currentBackoffMs = 0;
    lastPollSummary = "HTTP 200: " + respBody;
    if (!showingImage) drawStatusScreen();

    JsonDocument resp;
    if (!deserializeJson(resp, respBody) && !resp["msg"].isNull()) {
      const int msgId = resp["msg"].as<int>();
      const String job = resp["job"] | "";
      const String arg = resp["arg"] | "";
      if (job == "image") {
        bool ok = handleImageJob(arg);
        queueResult(msgId, ok ? "done" : "refused", ok ? "Displayed on AtomS3R" : "Image decode failed");
      } else if (job == "letter" || job == "preset") {
        if (activeStationJob) {
          queueResult(msgId, "refused", "Station busy");
        } else {
          activeStationJob = true;
          activeJobId = msgId;
          activeJobType = job;
          activeJobArg = arg;
          activeJobStartMs = millis();
          drawStatusScreen(arg);
          Serial.printf("JOB=%d,%s,%s\n", msgId, job.c_str(), arg.c_str());
        }
      } else {
        queueResult(msgId, "refused", "Job not permitted via Post Office");
      }
    }
    return respBody;
  }

  serverReachable = false;
  lastPollSummary = "HTTP " + String(code);
  if (!manualTest) currentBackoffMs = currentBackoffMs == 0 ? 5000 : std::min<uint32_t>(currentBackoffMs * 2, 30000U);
  if (!showingImage) drawStatusScreen();
  return "{\"ok\":false,\"http\":" + String(code) + "}";
}

// --- Unified AtomS3R Web Page (Lab 1 + Lab 2 + Lab 3 Valve & UV LED) ---
const char kAtomPageHtml[] PROGMEM = R"HTML(
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>AtomS3R Lab 3 Settings & Tests</title>
  <style>
    body{font-family:system-ui,sans-serif;background:#0f172a;color:#f1f5f9;margin:0;padding:16px}
    .wrap{max-width:640px;margin:0 auto;display:grid;gap:14px}
    .card{background:#1e293b;border:1px solid #334155;border-radius:10px;padding:14px}
    h1{margin:0 0 6px;font-size:1.3rem} h2{margin:0 0 10px;font-size:1.05rem;color:#38bdf8}
    label{display:block;font-size:.85rem;color:#94a3b8;margin-top:8px}
    input,select,button{width:100%;box-sizing:border-box;padding:9px;border-radius:7px;border:1px solid #475569;background:#0f172a;color:#f1f5f9;margin-top:4px;font:inherit}
    button{background:#38bdf8;color:#0f172a;font-weight:700;border:none;cursor:pointer;margin-top:10px}
    button.sec{background:#334155;color:#f1f5f9}
    button.warn{background:#a855f7;color:#fff}
    button.stop{background:#ef4444;color:#fff}
    .grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:8px}
    .box{background:#0f172a;padding:10px;border-radius:8px;text-align:center}
    .val{font-size:1.15rem;font-weight:700;color:#86efac}
    .note{font-size:.82rem;color:#fbbf24;margin-top:6px}
    pre{background:#0f172a;padding:10px;border-radius:8px;overflow:auto;font-size:.82rem}
  </style>
</head>
<body>
<div class="wrap">
  <div class="card">
    <h1>AtomS3R Control & Settings (Lab 3)</h1>
    <div id="sysInfo" style="color:#94a3b8;font-size:.9rem">Loading...</div>
    <button type="button" class="stop" onclick="stopAll()">EMERGENCY OUTPUT OFF (Valve + UV)</button>
  </div>

  <div class="card">
    <h2>1. Solenoid Valve (Hardware Timer, GPIO <span id="vPin">-</span>)</h2>
    <label>Pulse Length (ms)</label><input id="vMs" type="number" min="10" max="5000">
    <label>Max Allowed Pulse (ms, hard cap 5000)</label><input id="vMax" type="number" min="50" max="5000">
    <button type="button" onclick="saveAll()">Save Valve Settings</button>
    <button type="button" class="sec" onclick="testValve()">Test Single Valve Pulse</button>
    <pre id="valveOut">Idle.</pre>
  </div>

  <div class="card">
    <h2>2. UV LED 405 nm (Atom Auto-Shutoff Timer, GPIO <span id="uvPin">-</span>)</h2>
    <div class="note">IN-ROOM ONLY with 405 nm eye protection &amp; light shield! Atom's hardware timer always turns the LED off even if browser/WiFi disconnects.</div>
    <label>Burn Time (ms)</label><input id="uvMs" type="number" min="50" max="30000">
    <label>Hard Max Burn Limit (ms, hard cap 30000)</label><input id="uvMax" type="number" min="100" max="30000">
    <button type="button" onclick="saveAll()">Save UV Settings</button>
    <button type="button" class="warn" onclick="testUv()">Test UV LED (In-Room Only)</button>
    <pre id="uvOut">Idle.</pre>
  </div>

  <div class="card">
    <h2>3. Pressure Sensor (Data-Aq Lab 2)</h2>
    <div class="grid3">
      <div class="box"><div>Raw ADC</div><div id="sAdc" class="val">-</div></div>
      <div class="box"><div>Voltage (mV)</div><div id="sMv" class="val">-</div></div>
      <div class="box"><div>Pressure (kPa)</div><div id="sKpa" class="val">-</div></div>
    </div>
    <button type="button" onclick="testSensor()">Test Pressure Sensor</button>
    <button type="button" class="sec" onclick="calZero()">Calibrate Ambient Zero</button>
    <label>Mode</label><select id="useOpamp"><option value="0">Raw</option><option value="1">Op-Amp</option></select>
    <label>Vs (V)</label><input id="vs" type="number" step="0.01">
    <label>Rf (kOhm)</label><input id="rf" type="number" step="0.1">
    <label>Rg + Wiper (kOhm)</label><input id="rg" type="number" step="0.1">
    <label>Vref (V)</label><input id="vref" type="number" step="0.001">
    <button type="button" onclick="saveAll()">Save Sensor Settings</button>
  </div>

  <div class="card">
    <h2>4. Post Office (Postkontor HTTPS) &amp; WiFi</h2>
    <label>Server URL</label><input id="url">
    <label>Device Name</label><input id="dev">
    <label>Atom API Key</label><input id="apikey" type="password" placeholder="(leave blank to keep)">
    <label>Poll Interval (s)</label><input id="poll" type="number" min="1" max="60">
    <label>Lab WiFi SSID</label><input id="ssid">
    <label>Lab WiFi Password</label><input id="wpass" type="password" placeholder="(leave blank to keep)">
    <button type="button" onclick="saveAll(true)">Save &amp; Reconnect</button>
    <button type="button" class="sec" onclick="testPost()">Test Post Office Poll</button>
    <pre id="postOut">No test yet.</pre>
  </div>
</div>
<script>
async function loadCfg(){
  const d = await (await fetch('/api/config')).json();
  document.getElementById('sysInfo').textContent =
    `IP: ${d.ip} | WiFi: ${d.wifi_connected?'OK':'AP'} | Post: ${d.server_ok?'OK':'Offline'} | Valve: ${d.valve_on?'ON':'OFF'} | UV: ${d.uv_on?'ON':'OFF'}`;
  document.getElementById('vPin').textContent = d.valve_pin;
  document.getElementById('uvPin').textContent = d.uv_pin;
  document.getElementById('vMs').value = d.v_ms;
  document.getElementById('vMax').value = d.v_max;
  document.getElementById('uvMs').value = d.uv_ms;
  document.getElementById('uvMax').value = d.uv_max;
  document.getElementById('useOpamp').value = d.use_opamp?'1':'0';
  document.getElementById('vs').value = d.vs;
  document.getElementById('rf').value = d.rf;
  document.getElementById('rg').value = d.rg;
  document.getElementById('vref').value = d.vref;
  document.getElementById('url').value = d.url;
  document.getElementById('dev').value = d.dev;
  document.getElementById('poll').value = d.poll;
  document.getElementById('ssid').value = d.ssid;
}
async function testValve(){
  const ms = parseInt(document.getElementById('vMs').value, 10);
  const r = await fetch('/api/valve/test',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ms})});
  document.getElementById('valveOut').textContent = await r.text();
}
async function testUv(){
  const ms = parseInt(document.getElementById('uvMs').value, 10);
  const r = await fetch('/api/uv/test',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ms})});
  document.getElementById('uvOut').textContent = await r.text();
}
async function stopAll(){
  await fetch('/api/outputs/stop',{method:'POST'});
  document.getElementById('valveOut').textContent = 'STOPPED';
  document.getElementById('uvOut').textContent = 'STOPPED';
}
async function testSensor(){
  const d = await (await fetch('/api/sensor/test')).json();
  document.getElementById('sAdc').textContent = d.raw_adc;
  document.getElementById('sMv').textContent = d.millivolts;
  document.getElementById('sKpa').textContent = `${d.gauge_kpa.toFixed(1)} (abs ${d.abs_kpa.toFixed(1)})`;
}
async function calZero(){ await fetch('/api/sensor/calibrate',{method:'POST'}); testSensor(); }
async function testPost(){
  document.getElementById('postOut').textContent = 'Polling...';
  document.getElementById('postOut').textContent = await (await fetch('/api/post/test',{method:'POST'})).text();
  loadCfg();
}
async function saveAll(reconnect=false){
  const body = {
    v_ms: parseInt(document.getElementById('vMs').value,10),
    v_max: parseInt(document.getElementById('vMax').value,10),
    uv_ms: parseInt(document.getElementById('uvMs').value,10),
    uv_max: parseInt(document.getElementById('uvMax').value,10),
    use_opamp: document.getElementById('useOpamp').value==='1',
    vs: parseFloat(document.getElementById('vs').value),
    rf: parseFloat(document.getElementById('rf').value),
    rg: parseFloat(document.getElementById('rg').value),
    vref: parseFloat(document.getElementById('vref').value),
    url: document.getElementById('url').value.trim(),
    dev: document.getElementById('dev').value.trim(),
    apikey: document.getElementById('apikey').value.trim(),
    poll: parseInt(document.getElementById('poll').value,10),
    ssid: document.getElementById('ssid').value.trim(),
    wpass: document.getElementById('wpass').value,
    reconnect
  };
  const r = await fetch('/api/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
  alert(r.ok ? 'Saved!' : 'Save failed');
  document.getElementById('apikey').value = '';
  document.getElementById('wpass').value = '';
  loadCfg();
}
loadCfg(); testSensor();
</script>
</body>
</html>
)HTML";

bool requireWebAuth() {
  if (!webServer.authenticate("atom", webPass.c_str())) {
    webServer.requestAuthentication(BASIC_AUTH, "AtomS3R Settings");
    return false;
  }
  return true;
}

void setupWebRoutes() {
  webServer.on("/", HTTP_GET, []() {
    if (!requireWebAuth()) return;
    webServer.send_P(200, "text/html", kAtomPageHtml);
  });

  webServer.on("/api/config", HTTP_GET, []() {
    if (!requireWebAuth()) return;
    JsonDocument doc;
    doc["ip"] = (WiFi.status() == WL_CONNECTED) ? WiFi.localIP().toString() : WiFi.softAPIP().toString();
    doc["wifi_connected"] = (WiFi.status() == WL_CONNECTED);
    doc["server_ok"] = serverReachable;
    doc["valve_pin"] = VALVE_PIN;
    doc["uv_pin"] = UV_LED_PIN;
    doc["valve_on"] = static_cast<bool>(valveActive);
    doc["uv_on"] = static_cast<bool>(uvActive);
    doc["v_ms"] = valvePulseMs;
    doc["v_max"] = valveMaxMs;
    doc["uv_ms"] = uvBurnMs;
    doc["uv_max"] = uvMaxMs;
    doc["use_opamp"] = useOpamp;
    doc["vs"] = sensorVs;
    doc["rf"] = opampRf;
    doc["rg"] = opampRg;
    doc["vref"] = opampVref;
    doc["url"] = serverUrl;
    doc["dev"] = deviceName;
    doc["poll"] = pollIntervalSec;
    doc["ssid"] = wifiSsid;
    String out;
    serializeJson(doc, out);
    webServer.send(200, "application/json", out);
  });

  webServer.on("/api/config", HTTP_POST, []() {
    if (!requireWebAuth()) return;
    JsonDocument doc;
    if (deserializeJson(doc, webServer.arg("plain"))) {
      webServer.send(400, "application/json", "{\"ok\":false}");
      return;
    }
    if (!doc["v_max"].isNull()) valveMaxMs = clampU32(doc["v_max"].as<uint32_t>(), 50, kValveHardCapMs);
    if (!doc["v_ms"].isNull()) valvePulseMs = clampU32(doc["v_ms"].as<uint32_t>(), 10, valveMaxMs);
    if (!doc["uv_max"].isNull()) uvMaxMs = clampU32(doc["uv_max"].as<uint32_t>(), 100, kUvHardCapMs);
    if (!doc["uv_ms"].isNull()) uvBurnMs = clampU32(doc["uv_ms"].as<uint32_t>(), 50, uvMaxMs);
    if (!doc["use_opamp"].isNull()) useOpamp = doc["use_opamp"].as<bool>();
    if (!doc["vs"].isNull() && doc["vs"].as<float>() > 1.0f) sensorVs = doc["vs"].as<float>();
    if (!doc["rf"].isNull()) opampRf = doc["rf"].as<float>();
    if (!doc["rg"].isNull() && doc["rg"].as<float>() > 0.1f) opampRg = doc["rg"].as<float>();
    if (!doc["vref"].isNull()) opampVref = doc["vref"].as<float>();
    if (!doc["url"].isNull() && !doc["url"].as<String>().isEmpty()) serverUrl = doc["url"].as<String>();
    if (!doc["dev"].isNull() && !doc["dev"].as<String>().isEmpty()) deviceName = doc["dev"].as<String>();
    if (!doc["apikey"].isNull() && !doc["apikey"].as<String>().isEmpty()) atomApiKey = doc["apikey"].as<String>();
    if (!doc["poll"].isNull()) pollIntervalSec = clampU32(doc["poll"].as<uint32_t>(), 1, 60);
    if (!doc["ssid"].isNull()) wifiSsid = doc["ssid"].as<String>();
    if (!doc["wpass"].isNull() && !doc["wpass"].as<String>().isEmpty()) wifiPass = doc["wpass"].as<String>();
    saveSettings();
    webServer.send(200, "application/json", "{\"ok\":true}");
    if (doc["reconnect"] | false) {
      delay(200);
      connectWifi();
    }
  });

  webServer.on("/api/valve/test", HTTP_POST, []() {
    if (!requireWebAuth()) return;
    JsonDocument doc;
    deserializeJson(doc, webServer.arg("plain"));
    uint32_t ms = doc["ms"] | valvePulseMs;
    String err;
    if (!triggerValvePulse(ms, err)) {
      webServer.send(400, "application/json", "{\"ok\":false,\"error\":\"" + err + "\"}");
      return;
    }
    webServer.send(200, "application/json", "{\"ok\":true,\"valve_ms\":" + String(ms) + "}");
  });

  webServer.on("/api/uv/test", HTTP_POST, []() {
    if (!requireWebAuth()) return;
    JsonDocument doc;
    deserializeJson(doc, webServer.arg("plain"));
    uint32_t ms = doc["ms"] | uvBurnMs;
    String err;
    if (!triggerUvBurn(ms, err)) {
      webServer.send(400, "application/json", "{\"ok\":false,\"error\":\"" + err + "\"}");
      return;
    }
    webServer.send(200, "application/json", "{\"ok\":true,\"uv_ms\":" + String(ms) + ",\"auto_off\":true}");
  });

  webServer.on("/api/outputs/stop", HTTP_POST, []() {
    if (!requireWebAuth()) return;
    stopOutputsNow();
    webServer.send(200, "application/json", "{\"ok\":true}");
  });

  webServer.on("/api/sensor/test", HTTP_GET, []() {
    if (!requireWebAuth()) return;
    const SensorReading r = readSensorNow();
    JsonDocument doc;
    doc["raw_adc"] = r.rawAdc;
    doc["millivolts"] = r.millivolts;
    doc["abs_kpa"] = r.absKpa;
    doc["gauge_kpa"] = r.gaugeKpa;
    String out;
    serializeJson(doc, out);
    webServer.send(200, "application/json", out);
  });

  webServer.on("/api/sensor/calibrate", HTTP_POST, []() {
    if (!requireWebAuth()) return;
    calibrateBaseline();
    webServer.send(200, "application/json", "{\"ok\":true}");
  });

  webServer.on("/api/post/test", HTTP_POST, []() {
    if (!requireWebAuth()) return;
    webServer.send(200, "application/json", performOnePoll(true));
  });

  webServer.begin();
}

void handleSerialLine(const String &line) {
  if (line.startsWith("{")) {
    // Data-Aq Lab 3 JSON command protocol: {"cmd":"dispense","ms":200} | {"cmd":"uv","ms":5000} | {"cmd":"clear"}
    JsonDocument doc;
    if (!deserializeJson(doc, line)) {
      const String cmd = doc["cmd"] | "";
      String err;
      if (cmd == "dispense") {
        uint32_t ms = doc["ms"] | valvePulseMs;
        if (triggerValvePulse(ms, err)) Serial.printf("{\"ok\":true,\"cmd\":\"dispense\",\"ms\":%lu}\n", static_cast<unsigned long>(ms));
        else Serial.printf("{\"ok\":false,\"error\":\"%s\"}\n", err.c_str());
      } else if (cmd == "uv") {
        uint32_t ms = doc["ms"] | uvBurnMs;
        if (triggerUvBurn(ms, err)) Serial.printf("{\"ok\":true,\"cmd\":\"uv\",\"ms\":%lu,\"auto_off\":true}\n", static_cast<unsigned long>(ms));
        else Serial.printf("{\"ok\":false,\"error\":\"%s\"}\n", err.c_str());
      } else if (cmd == "clear") {
        stopOutputsNow();
        Serial.println("{\"ok\":true,\"cmd\":\"clear\"}");
      }
      return;
    }
  }

  if (line == "GET_CHAR") {
    Serial.printf("CHAR=%c\n", currentCharacter);
  } else if (line == "STATUS") {
    const SensorReading r = readSensorNow();
    Serial.printf("STATUS wifi=%d ip=%s valve=%d uv=%d adc=%d mv=%d kpa=%.1f\n",
                  WiFi.status() == WL_CONNECTED ? 1 : 0,
                  (WiFi.status() == WL_CONNECTED ? WiFi.localIP() : WiFi.softAPIP()).toString().c_str(),
                  valveActive ? 1 : 0, uvActive ? 1 : 0, r.rawAdc, r.millivolts, r.gaugeKpa);
  } else if (line.startsWith("ROBOT_STATE=")) {
    robotState = line.substring(12);
    robotState.trim();
  } else if (line.startsWith("JOB_RESULT=")) {
    String rest = line.substring(11);
    int c1 = rest.indexOf(',');
    if (c1 > 0) {
      int id = rest.substring(0, c1).toInt();
      String rem = rest.substring(c1 + 1);
      int c2 = rem.indexOf(',');
      String st = (c2 > 0) ? rem.substring(0, c2) : rem;
      String why = (c2 > 0) ? rem.substring(c2 + 1) : "";
      st.trim();
      why.trim();
      if (activeStationJob && id == activeJobId) {
        activeStationJob = false;
        drawStatusScreen();
      }
      queueResult(id, st, why);
    }
  } else if (line.startsWith("SET_WIFI=")) {
    String rest = line.substring(9);
    int sep = rest.indexOf('|');
    if (sep > 0) {
      wifiSsid = rest.substring(0, sep);
      wifiPass = rest.substring(sep + 1);
      saveSettings();
      connectWifi();
    }
  }
}

void pollSerial() {
  static String buf;
  while (Serial.available() > 0) {
    char c = static_cast<char>(Serial.read());
    if (c == '\r') continue;
    if (c == '\n') {
      buf.trim();
      if (!buf.isEmpty()) handleSerialLine(buf);
      buf = "";
    } else if (buf.length() < 256) {
      buf += c;
    }
  }
}

void updateButton() {
  M5.update();
  if (!M5.BtnA.isPressed()) longPressHandled = false;
  if (M5.BtnA.wasDoubleClicked()) {
    numericMode = !numericMode;
    currentCharacter = numericMode ? currentDigit : currentLetter;
    saveCurrentSelection();
    drawStatusScreen();
    Serial.printf("MODE=%s\nCHAR=%c\n", numericMode ? "NUMERIC" : "ALPHA", currentCharacter);
  } else if (M5.BtnA.wasSingleClicked()) {
    if (numericMode) {
      currentDigit = (currentDigit == '9') ? '0' : currentDigit + 1;
      currentCharacter = currentDigit;
    } else {
      currentLetter = (currentLetter == 'Z') ? 'A' : currentLetter + 1;
      currentCharacter = currentLetter;
    }
    saveCurrentSelection();
    drawStatusScreen();
    Serial.printf("CHAR=%c\n", currentCharacter);
  } else if (!longPressHandled && M5.BtnA.pressedFor(700)) {
    longPressHandled = true;
    Serial.printf("PRINT=%c\n", currentCharacter);
  }
}

}  // namespace

void setup() {
  Serial.begin(kSerialBaud);
  delay(1200);
  M5.begin();
  analogReadResolution(12);
  analogSetAttenuation(ADC_11db);

  initHardwareTimers();
  loadSettings();
  Serial.println("ATOMS3R_LAB3_BOOT");
  drawStatusScreen("BOOT");
  connectWifi();
  setupWebRoutes();
  drawStatusScreen();
}

void loop() {
  pollSerial();
  updateButton();
  webServer.handleClient();

  const uint32_t now = millis();
  if (activeStationJob && now - activeJobStartMs > kStationJobTimeoutMs) {
    activeStationJob = false;
    drawStatusScreen();
    queueResult(activeJobId, "refused", "Station timeout");
  }

  const uint32_t intervalMs = std::max<uint32_t>(pollIntervalSec * 1000U, currentBackoffMs);
  if (now - lastPollMs >= intervalMs) {
    lastPollMs = now;
    if (WiFi.status() != WL_CONNECTED && !wifiSsid.isEmpty()) WiFi.reconnect();
    performOnePoll(false);
  }
}
