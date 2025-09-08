# 1....File นี้ เป็นส่วนหัวใจ ของ หุ่น  ซึ่งมันเป็นส่วนที่สั่งงาน Servo ทั้ง 5 ตัวให้หมุุนไปยังองศาเป้าหมาย ที่อยู่ใน Def goto()

import pyfirmata2
import time

class RobotArm(object):
    theta0 = 90.0; 
    theta1 = 90.0;
    theta2 = 90.0;
    theta3 = 90.0;
    theta4 = 0.0;
 
    board = None
    servo0 = None
    servo1 = None
    servo2 = None
    servo3 = None
    servo4 = None

    def __init__(self):
        print("in __init__")
        self.theta0 = 0.0
        self.theta1 = 90.0
        self.theta2 = 90.0
        self.theta3 = 90.0
        self.theta4 = 90.0

        self.board = pyfirmata2.Arduino('COM11')

        time.sleep(2)  # รอให้อาร์ดูอิโน่เสถียร

        self.servo0 = self.board.get_pin('d:3:s')
        self.board.servo_config(3, angle=self.theta0)
        time.sleep(0.05)
        self.servo0.write(self.theta0)

        self.servo1 = self.board.get_pin('d:5:s')
        self.board.servo_config(5, angle=self.theta1)
        time.sleep(0.05)
        self.servo1.write(self.theta1)

        self.servo2 = self.board.get_pin('d:6:s')
        self.board.servo_config(6, angle=self.theta2)
        time.sleep(0.05)
        self.servo2.write(self.theta2)

        self.servo3 = self.board.get_pin('d:9:s')
        self.board.servo_config(9, angle=self.theta3)
        time.sleep(0.05)
        self.servo3.write(self.theta3)

        self.servo4 = self.board.get_pin('d:10:s')
        self.board.servo_config(10, angle=self.theta4)
        time.sleep(0.05)
        self.servo4.write(self.theta4)

    def set0(self, theta0_desired):  # เอว
        dltime = 0.015
        theta0_desired = max(theta0_desired, 0.0)
        theta0_desired = min(theta0_desired, 180.0)
        while abs(self.theta0-theta0_desired)>0.1:
            if self.theta0 <= theta0_desired:
                self.theta0 = self.theta0 + 1.0
            elif self.theta0 > theta0_desired:
                self.theta0 = self.theta0 - 1.0

            self.servo0.write(self.theta0)
            time.sleep(dltime)
        print("_____Rotate เอว = " + str(self.theta0) + "  ,  " + str(self.theta1) + "  ,  " + str(self.theta2)+ "  ,  " + str(self.theta3))

    def set1(self, theta1_desired):   # ไหล่
        dltime = 0.015
        theta1_desired = max(theta1_desired, 0.0)
        theta1_desired = min(theta1_desired, 180.0)
        while abs(self.theta1-theta1_desired)>0.1:
            if self.theta1 <= theta1_desired:
                self.theta1 = self.theta1 + 1.0
            elif self.theta1 > theta1_desired:
                self.theta1 = self.theta1 - 1.0

            self.servo1.write(self.theta1)
            time.sleep(dltime)
        print(str(self.theta0) + "_____Rotate ไหล่ = " + str(self.theta1) + "  ,  " + str(self.theta2)+ "  ,  " + str(self.theta3))
  
    def set2(self, theta2_desired):   # ศอก
        dltime = 0.015

        # กลับค่ามุม: 0 → 180, 180 → 0
        theta2_mapped = 180.0 - max(0.0, min(theta2_desired, 180.0))

        while abs(self.theta2 - theta2_mapped) > 0.1:
            if self.theta2 < theta2_mapped:
                self.theta2 += 1.0
            else:
                self.theta2 -= 1.0

            self.servo2.write(self.theta2)
            time.sleep(dltime)

        self.theta2 = theta2_mapped  # อัปเดตค่ามุมล่าสุด
        print(str(self.theta0) + "  ,  " + str(self.theta1) + "_____Rotate ศอก = " + str(self.theta2)+ "  ,  " + str(self.theta3))
  
    def set3(self, theta3_desired):  #ข้อมือ
        dltime = 0.015
        theta3_desired = max(theta3_desired, 0.0)
        theta3_desired = min(theta3_desired, 180.0)
        while abs(self.theta3-theta3_desired)>0.1:
            if self.theta3 <= theta3_desired:
                self.theta3 = self.theta3 + 1.0
            elif self.theta3 > theta3_desired:
                self.theta3 = self.theta3 - 1.0

            self.servo3.write(self.theta3)
            time.sleep(dltime)
        print(str(self.theta0) + "  ,  " + str(self.theta1) + "  ,  " + str(self.theta2)+ "_____Rotate ข้อมือ = " + str(self.theta3))

    def set4(self, theta4_desired):  #นิ้ว
        dltime = 0.015
        theta4_desired = max(theta4_desired, 0.0)
        theta4_desired = min(theta4_desired, 90.0)
        while abs(self.theta4-theta4_desired)>0.1:
            if self.theta4 <= theta4_desired:
                self.theta4 = self.theta4 + 1.0
            elif self.theta4 > theta4_desired:
                self.theta4 = self.theta4 - 1.0

            self.servo4.write(self.theta4)
            time.sleep(dltime)
        print('เรียกใช้ มือ ให้ ทำงาน..........................')
            
    def goto(self, theta0_desired, theta1_desired, theta2_desired, theta3_desired):
        self.set0(theta0_desired)
        self.set1(theta1_desired)
        self.set2(theta2_desired)
        self.set3(theta3_desired)

        print("_________________________________________________End Pont = "+ str(self.theta0) + "  ,  " + str(self.theta1) + "  ,  " + str(self.theta2)+ "  ,  " + str(self.theta3))
        time.sleep(0.1)

    def openHand(self):
        self.set4(40.0)
        print('  --------------------------- ปล่อย มือ    ')
        
    def closeHand(self):
        self.set4(20)
        print('  --------------------------- จับ ของ    ')