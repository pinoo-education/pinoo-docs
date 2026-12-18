---
icon: material/spider
---

# Bluetooth-Controlled Spider

In this project you will build a walking spider with Pinoo Moto and two DC motors and drive it from the **Pinoo Spider** screen of the **Pinoo Control Center** app.

!!! warning "Warning"

    This project does not work with the Live Mode firmware; you need to upload the code below. Re-upload the Live Mode firmware to go back to the other projects.

***

## 1. What Do You Need?

| Part | Description |
| --- | --- |
| Pinoo Moto | The board itself |
| 2 DC motors | Left and right leg mechanisms |
| Motor power | External batteries or a power supply. USB is not enough to turn the motors |
| Phone | With the **Pinoo Control Center** app installed |

## 2. Motor Connections

| Leg mechanism | Board output |
| --- | --- |
| Left | M1 |
| Right | M2 |

If a motor turns the wrong way, set its direction to `-1` in the `MOTORS` table at the top of the code.

## 3. Step by Step

<div class="pinoo-steps" markdown>

### Upload the code
In the Arduino IDE select **Tools > Board > Pinoo AVR Boards > Pinoo Moto** and upload the code below. **Remove the ESP-01 module first if it is in its socket.**

### Connect motors and power
Plug the motors into M1 and M2 and connect motor power.

### Connect from the phone
In the app choose the **Moto** board, then the **Pinoo Spider** project. Pick the built-in module (**JDY-23**) or the external Bluetooth module you fitted.

### Walk
Press **Enable**, then hold the direction keys. The spider stops when you let go. Set the speed with the slider at the bottom.

</div>

***

## 4. Code

```cpp
// Pinoo Moto · iki sarı DC motorlu örümcek · JDY-23 · Pinoo_Orumcek tablet kumandası
#include <Wire.h>

// Kart üzerindeki M numaraları. Ters takılı motor için yalnızca yönü -1 yapın.
struct Motor {
  uint8_t port;
  int8_t direction;
};
const Motor MOTORS[] = {
  {1, +1},  // Sol bacak mekanizması: DC M1
  {2, +1}   // Sağ bacak mekanizması: DC M2
};
const uint8_t MOTOR_COUNT = sizeof(MOTORS) / sizeof(MOTORS[0]);
// PCA9685: I2C adresi ve bu kartın DC motorlar için kullandığı yazmaçlar.
const uint8_t PCA_ADDRESS = 0x40;
const uint8_t REG_MODE1 = 0x00, REG_MODE2 = 0x01, REG_LED0_ON_L = 0x06;
const uint8_t REG_ALL_LED_OFF_H = 0xFD, REG_PRESCALE = 0xFE;
const uint8_t MODE1_SLEEP = 0x10, MODE1_AUTOINCREMENT = 0x20, MODE1_RESTART = 0x80;
const uint8_t MODE2_OUTDRV = 0x04;
const uint16_t FULL_OFF = 0x1000;
// round(27 MHz / (4096 x 1000 Hz)) - 1 = 6, karttaki önceki ayar.
const uint8_t MOTOR_PRESCALE = 6;
// 0: yerel Pinoo Moto MultiDC örneğindeki sürüş (motor başına iki köprü girişi).
// 1: Pinoo AVR Boards 1.0.7 setSpeed davranışı (bir yön ve bir hız girişi).
#ifndef PINOO_ORUMCEK_YON_PWM
#define PINOO_ORUMCEK_YON_PWM 0
#endif

// JDY-23: @ + sekiz iki basamaklı HEX hız + ; (18 ASCII bayt).
// İlk iki değer sol/sağdır. 00 = tam geri, 7F = dur, FE = tam ileri.
class ControlProtocol {
 public:
  static const uint32_t WATCHDOG_MS = 750;
  static const uint32_t FRAME_TIMEOUT_MS = 100;
  int8_t speeds[8];
  bool armed;

  ControlProtocol() : armed(false), receiving(false), length(0), digits{},
                      lastValid(0), frameStarted(0) { clearSpeeds(); }

  void tick(uint32_t now) {
    if (armed && (uint32_t)(now - lastValid) >= WATCHDOG_MS) stop();
    if (receiving && (uint32_t)(now - frameStarted) >= FRAME_TIMEOUT_MS) {
      receiving = false;
      length = 0;
    }
  }

  void feed(char ch, uint32_t now) {
    tick(now);
    if (ch == '@') {
      receiving = true;
      length = 0;
      frameStarted = now;
      return;
    }
    if (!receiving) return;
    if (ch == ';') {
      receiving = false;
      if (length != 16) return;
      int8_t next[8];
      bool neutral = true;
      for (uint8_t i = 0; i < 8; ++i) {
        uint8_t value = (digits[i * 2] << 4) | digits[i * 2 + 1];
        // Örümcek uygulaması sadece ilk iki motoru kullanır. Hatalı
        // paket hiçbir çıkışı değiştirmesin ve zaman aşımını yenilemesin.
        if (value == 255 || (i >= 2 && value != 127)) return;
        next[i] = (int16_t)value - 127;
        if (next[i] != 0) neutral = false;
      }
      // Startup/recovery requires an all-zero packet before motion is allowed.
      if (!armed && !neutral) return;
      armed = true;
      lastValid = now;
      for (uint8_t i = 0; i < 8; ++i) speeds[i] = next[i];
      return;
    }
    int8_t digit = hex(ch);
    if (digit < 0 || length >= 16) {
      receiving = false;
      length = 0;
      return;
    }
    digits[length++] = digit;
  }

 private:
  bool receiving;
  uint8_t length;
  uint8_t digits[16];
  uint32_t lastValid;
  uint32_t frameStarted;
  void clearSpeeds() { for (uint8_t i = 0; i < 8; ++i) speeds[i] = 0; }
  void stop() { clearSpeeds(); armed = false; receiving = false; length = 0; }
  static int8_t hex(char ch) {
    if (ch >= '0' && ch <= '9') return ch - '0';
    if (ch >= 'A' && ch <= 'F') return ch - 'A' + 10;
    if (ch >= 'a' && ch <= 'f') return ch - 'a' + 10;
    return -1;
  }
};

ControlProtocol control;
int8_t applied[MOTOR_COUNT] = {};
bool driverReady = false;
uint32_t lastDriverAttempt = 0;

bool writePcaRegister(uint8_t reg, uint8_t value) {
  Wire.beginTransmission(PCA_ADDRESS);
  Wire.write(reg);
  Wire.write(value);
  return Wire.endTransmission() == 0;
}

bool setChannelDuty(uint8_t channel, uint16_t offTick) {
  // Dört ardışık bayt: ON_L, ON_H, OFF_L, OFF_H. ON sayacı daima sıfır.
  const uint8_t values[] = {0, 0, lowByte(offTick), highByte(offTick)};
  Wire.beginTransmission(PCA_ADDRESS);
  Wire.write(static_cast<uint8_t>(REG_LED0_ON_L + 4 * channel));
  Wire.write(values, sizeof(values));
  return Wire.endTransmission() == 0;
}

bool allOutputsOff() {
  // Tek I2C yazmasıyla 16 kanalın OFF_H bitini ayarla. Otomatik artış gerekmez.
  return writePcaRegister(REG_ALL_LED_OFF_H, highByte(FULL_OFF));
}

// Güncel AVR Wire'da takılan I2C aktarımını sınırla. Eski Pinoo Studio
// sürümlerindeki Wire aynı isteğe bağlı metodu sunmaz.
struct WireOptions {
  template <typename Bus>
  static auto enableTimeout(Bus *bus) -> decltype(bus->setWireTimeout(5000UL, true), void()) {
    bus->setWireTimeout(5000UL, true);
  }
  static void enableTimeout(...) {}
};

void drainSerial() {
  while (Serial.available() > 0) Serial.read();
}

bool startDriver() {
  lastDriverAttempt = millis();
  if (!allOutputsOff()) return false;
  // Frekans bölücüsü yalnızca uyku modunda yazılabilir.
  if (!writePcaRegister(REG_MODE1, MODE1_SLEEP | MODE1_AUTOINCREMENT)) return false;
  if (!writePcaRegister(REG_PRESCALE, MOTOR_PRESCALE)) return false;
  if (!writePcaRegister(REG_MODE2, MODE2_OUTDRV)) return false;
  if (!allOutputsOff()) return false;  // Osilatör uyanırken çıkışlar kapalı kalsın.
  if (!writePcaRegister(REG_MODE1, MODE1_AUTOINCREMENT)) return false;
  delayMicroseconds(600);  // Yeniden başlatma öncesi osilatör en az 500 µs ister.
  if (!writePcaRegister(REG_MODE1, MODE1_AUTOINCREMENT | MODE1_RESTART)) return false;
  for (uint8_t i = 0; i < MOTOR_COUNT; ++i) applied[i] = 0;
  control = ControlProtocol();
  drainSerial();
  return true;
}

bool updateOutputs() {
  int8_t next[MOTOR_COUNT];
  bool reversing = false;
  // Önce duracak veya ters yöne geçecek motorların iki girişini kapat.
  for (uint8_t i = 0; i < MOTOR_COUNT; ++i) {
    const uint8_t slot = MOTORS[i].port - 1;
    next[i] = control.speeds[i] * MOTORS[i].direction;
    if (applied[i] == 0 || (int16_t)applied[i] * next[i] > 0) continue;
    const uint8_t channel = 2 * slot;
    if (!setChannelDuty(channel + 1, FULL_OFF)) return false;
    if (!setChannelDuty(channel, FULL_OFF)) return false;
    if (next[i] != 0) reversing = true;
  }
  if (reversing) delayMicroseconds(200);

  for (uint8_t i = 0; i < MOTOR_COUNT; ++i) {
    const int8_t speed = next[i];
    if (speed == applied[i]) continue;
    if (speed != 0) {
      const uint8_t magnitude = abs(speed);
      const uint16_t duty = (magnitude * 4095UL + 63UL) / 127UL;
      const uint8_t base = 2 * (MOTORS[i].port - 1);
#if PINOO_ORUMCEK_YON_PWM
      if (speed < 0 && applied[i] >= 0 && !setChannelDuty(base, 4095)) return false;
      if (!setChannelDuty(base + 1, duty)) return false;
#else
      const uint8_t driveChannel = base + (speed > 0 ? 1 : 0);
      if (!setChannelDuty(driveChannel, duty)) return false;
#endif
    }
    applied[i] = speed;
  }
  return true;
}

void applyOrStop() {
  if (!updateOutputs()) {
    allOutputsOff();
    driverReady = false;
    lastDriverAttempt = millis();
  }
}

void setup() {
  Serial.begin(9600);  // Kart üzerindeki JDY-23: D0/RX ve D1/TX
  Wire.begin();
  Wire.setClock(400000);
  WireOptions::enableTimeout(&Wire);
  driverReady = startDriver();
}

void loop() {
  if (!driverReady) {
    drainSerial();
    if ((uint32_t)(millis() - lastDriverAttempt) >= 250) driverReady = startDriver();
    return;
  }
  control.tick(millis());
  applyOrStop();
  for (uint8_t n = 0; driverReady && n < 32 && Serial.available() > 0; ++n) {
    const char ch = (char)Serial.read();
    control.feed(ch, millis());
    // Sıra içinde bir DUR paketi varsa daha sonraki çerçeveden önce uygula.
    if (ch == ';') applyOrStop();
  }
}
```

***

## 5. How Does the Code Work?

The app sends packets shaped `@` + 16 HEX characters + `;`. Every two characters are one motor speed: `00` full reverse, `7F` stop, `FE` full forward. The first value is the left motor, the second the right one.

For safety the board waits for a "stop" packet before moving, and stops the motors if no valid packet arrives for 750 ms.
