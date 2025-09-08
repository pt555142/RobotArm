# SawPosition9.py
from RobotArm9 import *
from Search9 import *
import time

class SeeCase:
    #def __init__(self, arm, eye):
     #   self.arm = arm
     #   self.eye = eye

    def case():
        c = "non"
        round1 = "non"
        round2 = "non"
        E = RobotEye()
        A = RobotArmSerial()
        
        
        A.goto(90,90,90,180)
        A.goto(90,90,120,180)
        A.goto(90,130,120,180)
        A.goto(140,130,120,180)
        time.sleep(1)
        time.sleep(1)
        round1 = E.eye()
        print(f"Donus ที่มองเห็นในตำแหน่งที่ 1 มีสี {round1} นะคับ")

        A.goto(115,130,120,180)
        time.sleep(1)
        round2 = E.eye()
        print(f"Donus ที่มองเห็นในตำแหน่งที่ 2 มีสี {round2} นะคับ")
        A.goto(15,140,130,160)

        r1_r2 = round1 + round2

        match r1_r2:
            case "BG":
                c = "BGR"
            case "BR":
                c = "BRG"
            case "GB":
                c = "GBR"
            case "GR":
                c = "GRB"
            case "RG":
                c = "RGB"
            case "RB":
                c = "RBG"
            case _:
                c = "non"

        return c
