#include <Servo.h>

Servo servo0, servo1, servo2, servo3, servo4;
int currentAngles[5] = {90, 90, 90, 90, 90};  // ตำแหน่งปัจจุบันของเซอร์โว

void setup() {
  Serial.begin(9600);
  servo0.attach(3);   // TD8120MG
  servo1.attach(5);   // MG996R
  servo2.attach(6);   // MG996R
  servo3.attach(9);   // MG996R
  servo4.attach(10);  // MG90S
}

void loop() {
  if (Serial.available()) {
    String input = Serial.readStringUntil('\n');
    input.trim();
    if (input.length() == 0) return;

    int targetAngles[5];
    int count = sscanf(input.c_str(), "%d,%d,%d,%d,%d",
                       &targetAngles[0], &targetAngles[1], &targetAngles[2],
                       &targetAngles[3], &targetAngles[4]);

    if (count == 5) {
      targetAngles[0] = constrain(targetAngles[0], 0, 270);
      targetAngles[1] = constrain(targetAngles[1], 0, 180);
      targetAngles[2] = constrain(targetAngles[2], 0, 180);
      targetAngles[3] = constrain(targetAngles[3], 0, 180);
      targetAngles[4] = constrain(targetAngles[4], 0, 180);

      // เคลื่อนแบบช้า (Smooth move)
      for (int step = 0; step <= 100; step++) {
        for (int i = 0; i < 5; i++) {
          int angle = map(step, 0, 100, currentAngles[i], targetAngles[i]);
          writeServo(i, angle);
        }
        delay(10);  // ปรับช้าหรือเร็วที่นี่
      }

      // บันทึกมุมใหม่
      for (int i = 0; i < 5; i++) {
        currentAngles[i] = targetAngles[i];
      }
    }
  }
}

void writeServo(int index, int angle) {
  int pulse = 1500;  // Default
  switch (index) {
    case 0: pulse = map(angle, 0, 270, 800, 2200); servo0.writeMicroseconds(pulse); break;
    case 1: pulse = map(angle, 0, 180, 600, 2400); servo1.writeMicroseconds(pulse); break;
    case 2: pulse = map(angle, 0, 180, 600, 2400); servo2.writeMicroseconds(pulse); break;
    case 3: pulse = map(angle, 0, 180, 600, 2400); servo3.writeMicroseconds(pulse); break;
    case 4: pulse = map(angle, 0, 180, 700, 2300); servo4.writeMicroseconds(pulse); break;
  }
}
