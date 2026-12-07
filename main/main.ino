#include <Wire.h>
#include <LiquidCrystal_I2C.h>
#include <Servo.h>

const int TRIG_IN = 2;
const int ECHO_IN = 4;
const int TRIG_OUT = 7;
const int ECHO_OUT = 8;
const int SERVO_PIN = 9;
const int RGB_R = 3;
const int RGB_G = 5;

LiquidCrystal_I2C lcd(0x27, 16, 2);
Servo gate;

long distance(int trig, int echo) {
  digitalWrite(trig, LOW);
  delayMicroseconds(2);
  digitalWrite(trig, HIGH);
  delayMicroseconds(10);
  digitalWrite(trig, LOW);
  long t = pulseIn(echo, HIGH, 30000);
  if (t == 0) return 999;
  return t * 0.034 / 2;
}

void gateOpen() {
  gate.write(90);
  digitalWrite(RGB_R, LOW);
  digitalWrite(RGB_G, HIGH);
}

void gateClose() {
  gate.write(0);
  digitalWrite(RGB_R, HIGH);
  digitalWrite(RGB_G, LOW);
}

void lcdLine(int row, String text) {
  while (text.length() < 16) text += ' ';
  lcd.setCursor(0, row);
  lcd.print(text.substring(0, 16));
}

void setup() {
  Serial.begin(9600);
  Serial.setTimeout(50);
  pinMode(TRIG_IN, OUTPUT);
  pinMode(ECHO_IN, INPUT);
  pinMode(TRIG_OUT, OUTPUT);
  pinMode(ECHO_OUT, INPUT);
  pinMode(RGB_R, OUTPUT);
  pinMode(RGB_G, OUTPUT);

  gate.attach(SERVO_PIN);
  gateClose();

  lcd.init();
  lcd.backlight();
  lcdLine(0, "parking lot");
  lcdLine(1, "wait");
}

void loop() {
  while (Serial.available()) {
    String cmd = Serial.readStringUntil('\n');
    cmd.trim();
    if (cmd == "O") gateOpen();
    else if (cmd == "C") gateClose();
    else if (cmd.startsWith("L1:")) lcdLine(0, cmd.substring(3));
    else if (cmd.startsWith("L2:")) lcdLine(1, cmd.substring(3));
  }

  long dIn = distance(TRIG_IN, ECHO_IN);
  delay(30);
  long dOut = distance(TRIG_OUT, ECHO_OUT);
  Serial.print("D:");
  Serial.print(dIn);
  Serial.print(",");
  Serial.println(dOut);

  delay(150);
}
