# robot_arm_serial.py
import serial
import time

class RobotArm:
    def __init__(self, port='COM11', baudrate=9600):
        self.ser = serial.Serial(port, baudrate, timeout=2)
        time.sleep(2)  # รอให้อาร์ดูอิโนพร้อม

        self.theta0 = 90.0
        self.theta1 = 90.0
        self.theta2 = 90.0
        self.theta3 = 90.0
        self.theta4 = 40.0

    def send_angles(self):
        # เตรียมข้อความส่งไปยัง Arduino
        command = f"{int(self.theta0)},{int(self.theta1)},{int(self.theta2)},{int(self.theta3)},{int(self.theta4)}\n"
        self.ser.write(command.encode('utf-8'))
        print(">> ส่งคำสั่ง:", command.strip())

    def goto(self, t0, t1, t2, t3):
        self.theta0 = max(0, min(t0, 270))
        self.theta1 = max(0, min(t1, 180))
        self.theta2 = max(0, min(t2, 180))
        self.theta3 = max(0, min(t3, 180))
        self.send_angles()

    def openHand(self):
        self.theta4 = 40.0
        self.send_angles()
        print(">> ปล่อยมือ")

    def closeHand(self):
        self.theta4 = 20.0
        self.send_angles()
        print(">> จับของ")
