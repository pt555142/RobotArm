from RobotArm9 import *
from Search9 import *
import time

class SeeCase :
    
    #def __init__(self):
    #    pass
    
    def case():
        A = RobotArm()
        E = RobotEye()

        c = "non"
        round1 = "non"
        round2 = "non"
 
        A.goto(180,110,90,0)
        round1 = E.eye()
        time.sleep(1)
     
        round1 = E.eye()
        print(f"Donus ที่มองเห็นในตำแหน่งที่ 1 มีสี {round1} นะคับ")
        print(f"Donus ที่มองเห็นในตำแหน่งที่ 1 มีสี {round1} นะคับ")
        print(f"Donus ที่มองเห็นในตำแหน่งที่ 1 มีสี {round1} นะคับ")

        A.goto(135,110,90,0)
        time.sleep(1)
        round2 = E.eye()
        print(f"Donus ที่มองเห็นในตำแหน่งที่ 2 มีสี {round2} นะคับ")
        print(f"Donus ที่มองเห็นในตำแหน่งที่ 2 มีสี {round2} นะคับ")
        print(f"Donus ที่มองเห็นในตำแหน่งที่ 2 มีสี {round2} นะคับ")

        r1_r2 = round1+round2

        match r1_r2 :
            case "BG" :
                c = "BGR"
            case "BR" :
                c = "BRG"
            case "GB" :
                c = "GBR"
            case "GR" :
                c = "GRB"
            case "RG" :
                c = "RGB"
            case "RB" :
                c = "RBG"
            case _ :
                c = "non"
        return c
