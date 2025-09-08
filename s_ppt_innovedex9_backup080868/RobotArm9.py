import serial
import time

class RobotArmSerial:
    def __init__(self, port='COM11', baudrate=9600):
        self.ser = serial.Serial(port, baudrate, timeout=1)
        time.sleep(2)  # รอให้ Arduino reset

        # ตั้งค่ามุมเริ่มต้นไว้กลาง
        self.theta0 = 90.0
        self.theta1 = 90.0
        self.theta2 = 90.0
        self.theta3 = 90.0
        self.theta4 = 90.0

    def send_command(self, a0, a1, a2, a3, a4):
        command = f"#G,{int(a0)},{int(a1)},{int(a2)},{int(a3)},{int(a4)}\n"
        self.ser.write(command.encode())
        # สามารถ print(command) ได้เพื่อ debug
        self.theta0 = a0
        self.theta1 = a1
        self.theta2 = a2
        self.theta3 = a3
        self.theta4 = a4

    def goto(self, a0, a1, a2, a3, delay=0.015, steps=50):
        d0 = (a0 - self.theta0) / steps
        d1 = (a1 - self.theta1) / steps
        d2 = (a2 - self.theta2) / steps
        d3 = (a3 - self.theta3) / steps

        t0 = self.theta0
        t1 = self.theta1
        t2 = self.theta2
        t3 = self.theta3
        t4 = self.theta4  # มือ ไม่ขยับใน goto

        for i in range(steps):
            self.send_command(
                t0 + d0 * (i + 1),
                t1 + d1 * (i + 1),
                t2 + d2 * (i + 1),
                t3 + d3 * (i + 1),
                t4
            )
            time.sleep(delay)

        self.send_command(a0, a1, a2, a3, t4)
        
    def Hand(self):
    # Soft Grip — บีบทีละ 2° จนถึงเป้าหมาย
        target = 30  # มุมบีบ (ปรับได้ตามของจริง)
        current = self.theta4
        step = -2 if current > target else 2

        for angle in range(int(current), target, step):
            self.send_command(self.theta0, self.theta1, self.theta2, self.theta3, angle)
            time.sleep(0.02)

        self.send_command(self.theta0, self.theta1, self.theta2, self.theta3, target)
        time.sleep(0.3)  # รอให้บีบเสร็จ
        self.theta4 = target  # อัปเดตตำแหน่งล่าสุด


    def UnHand(self):
    # Soft Release — คลายทีละ 2° ไปที่มุมพัก
        target = 62  # มุมพัก (เปิดกว้างสุด แต่โหลดน้อย)
        current = self.theta4
        step = 2 if current < target else -2

        for angle in range(int(current), target, step):
            self.send_command(self.theta0, self.theta1, self.theta2, self.theta3, angle)
            time.sleep(0.02)

        self.send_command(self.theta0, self.theta1, self.theta2, self.theta3, target)
        time.sleep(0.3)  # รอให้คลายเสร็จ
        self.theta4 = target
        
        # ส่งคำสั่งตัดกำลัง servo4 ไป Arduino
        self.ser.write(b"#D,4\n")

    #def Hand(self):
        #self.send_command(self.theta0, self.theta1, self.theta2, self.theta3, 24)

    #def UnHand(self):
        #self.send_command(self.theta0, self.theta1, self.theta2, self.theta3, 62)

    def soft_start(self):
        print("Soft starting from current position...")
        time.sleep(1)
        self.goto(10, self.theta1, self.theta2, self.theta3)
        time.sleep(1)
        #self.goto(10, 110, self.theta2, self.theta3)
        #time.sleep(1)
        #self.goto(10, 110, 120, self.theta3)
        #time.sleep(1)
        #self.goto(10, 110, 120, 180)
        #time.sleep(1)


# ตัวอย่างการใช้งาน
if __name__ == "__main__":
    robot = RobotArmSerial()
    robot.soft_start()
