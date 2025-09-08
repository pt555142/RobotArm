#include <Servo.h>

Servo servo0; // TD8120MG (เอว)
Servo servo1; // MG996R (ไหล่)
Servo servo2; // MG996R (ศอก)
Servo servo3; // MG996R (ข้อมือ)
Servo servo4; // MG90S  (มือ)

void setup() {
  Serial.begin(9600);

  // Attach servo ทุกตัวก่อน
  servo0.attach(3);
  servo1.attach(5);
  servo2.attach(6);
  servo3.attach(9);
  servo4.attach(10);

  delay(100);  // รอให้ attach PWM เสถียร

  // กำหนดมุมเป้าหมาย
  const int target0 = 15;
  const int target1 = 90;
  const int target2 = 90;
  const int target3 = 150;
  const int target4 = 68;

  // ตั้งตำแหน่งเริ่มต้นให้ servo0 แมปอย่างถูกต้อง
  servo0.write(map(target0, 0, 180, 0, 225));

  // ตั้งตำแหน่งเริ่มต้นเซอร์โวอื่น
  servo1.write(38);
  delay(300);
  servo2.write(38);
  delay(300);
  servo3.write(38);
  delay(300);
  servo4.write(38);
  delay(300);

  // ขยับ servo4 (มือ) ทีเดียวเลย
  servo4.write(target4);
  delay(300);

  // หา max มุมเพื่อนำมาใช้วน for loop
  int maxAngle = target3;

  // Soft start ไล่ทีละองศา i=0..maxAngle
  for (int i = 50; i <= maxAngle; i++) {
    if (i <= target0) {
      servo0.write(map(i, 0, 180, 0, 225));
    }
    if (i <= target1) {
      servo1.write(i);
    }
    if (i <= target2) {
      servo2.write(i);
    }
    if (i <= target3) {
      servo3.write(i);
    }
    delay(25);
  }
}

void loop() {
  if (Serial.available()) {
    String cmd = Serial.readStringUntil('\n');

    // คำสั่งขยับ (#G)
    if (cmd.startsWith("#G")) {
      cmd.remove(0, 3);
      int angles[5];
      int i = 0;

      while (cmd.length() > 0 && i < 5) {
        int commaIndex = cmd.indexOf(',');
        if (commaIndex == -1) commaIndex = cmd.length();
        angles[i] = cmd.substring(0, commaIndex).toInt();
        cmd = cmd.substring(commaIndex + 1);
        i++;
      }

      servo0.write(map(angles[0], 0, 180, 0, 225));
      servo1.write(angles[1]);
      servo2.write(angles[2]);
      servo3.write(angles[3]);

      // ก่อนจะขยับมือ ต้อง attach ถ้ายังไม่ attach
      if (!servo4.attached()) {
        servo4.attach(10);
        delay(20);
      }
      servo4.write(angles[4]);
    }

    // คำสั่งตัดกำลัง (#D,4)
    else if (cmd.startsWith("#D,4")) {
      if (servo4.attached()) {
        servo4.detach();
      }
    }
  }
}
