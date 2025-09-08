# 1....File นี้ เป็นส่วนหัวใจ ของ หุ่น  ซึ่งมันเป็นส่วนที่สั่งงาน Servo ทั้ง 5 ตัวให้หมุุนไปยังองศาเป้าหมาย ที่อยู่ใน Def goto()

import pyfirmata2
import time
import serial.tools.list_ports

def find_arduino_port():
    ports = serial.tools.list_ports.comports()
    for port in ports:
        if "Arduino" in port.description or "CH340" in port.description:
            return port.device
    return None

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
        
        arduino_port = find_arduino_port()
        if arduino_port is None:
            raise Exception("ไม่พบ Arduino ที่เชื่อมต่อ!")
        self.board = pyfirmata2.Arduino(arduino_port)
        #print("in __init__")
        #self.board = pyfirmata2.Arduino('COM11')
        self.board.servo_config(3, angle = self.theta0)
        self.servo0 = self.board.get_pin('d:3:s')
        self.servo0.write(self.theta0)

        self.board.servo_config(5, angle = self.theta1)
        self.servo1 = self.board.get_pin('d:5:s')
        self.servo1.write(self.theta1)

        self.board.servo_config(6, angle = self.theta2)
        self.servo2 = self.board.get_pin('d:6:s')
        self.servo2.write(self.theta2)


        self.board.servo_config(9, angle = self.theta3)
        self.servo3 = self.board.get_pin('d:9:s')
        self.servo3.write(self.theta3)
        
        self.board.servo_config(10, angle = self.theta4)
        self.servo4 = self.board.get_pin('d:10:s')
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
        print(str(self.theta0) + "," + str(self.theta1) + "," + str(self.theta2)+ "," + str(self.theta3))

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
        print(str(self.theta0) + "," + str(self.theta1) + "," + str(self.theta2)+ "," + str(self.theta3))
  
    def set2(self, theta2_desired):   #ศอก
        dltime = 0.015
        theta2_desired = max(theta2_desired, 0.0)
        theta2_desired = min(theta2_desired, 180.0)
        while abs(self.theta2-theta2_desired)>0.1:
            if self.theta2 <= theta2_desired:
                self.theta2 = self.theta2 + 1.0
            elif self.theta2 > theta2_desired:
                self.theta2 = self.theta2 - 1.0

            self.servo2.write(self.theta2)
            time.sleep(dltime)
        print(str(self.theta0) + "," + str(self.theta1) + "," + str(self.theta2)+ "," + str(self.theta3))
        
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
        print(str(self.theta0) + "," + str(self.theta1) + "," + str(self.theta2)+ "," + str(self.theta3))        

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

        print(str(self.theta0) + "," + str(self.theta1) + "," + str(self.theta2)+ "," + str(self.theta3))
        time.sleep(0.1)

    def openHand(self):
        self.set4(90)
        print('  --------------------------- ปล่อย มือ    ')
        
    def closeHand(self):
        self.set4(17)
        print('  --------------------------- จับ ของ    ')