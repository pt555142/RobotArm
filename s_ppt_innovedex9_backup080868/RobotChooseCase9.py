#3..... File นี้เป็น File สำดับที่ 3  ซึ่งบรรจุ หน้าที่ทำงานไว้ 6 หน้าที่ รองรับ ว่าจะเลือกหน้าที่ใด ให้ ทำงาน

from RobotPath9 import *
from RobotArm9 import *
import time

M = Move()
#R = RobotArmSerial()
#####################################################1
def RGB():  # จุดที่ 1 เป็น Red จุดที่ 2 เป็น Green และจุดสุดท้ายเป็น Blue  (หุ่นจะหยิบ Red Green และ Blue เรียงกันไปโดยลำดับ)
###########
###____R
    M.UnHand()           ###1  
    M.Base_to_Pos1()     ###2     
    M.Pos1ArmDown()
    M.Hand()             ###3 
    M.Pos1ArmUp()        ###4  Point 1
    M.Pos1_to_base()     ###5      
    M.UnHand()           ###6
###____G
    M.Base_to_Pos2()            ###1
    M.Pos2ArmDown()             ###2
    M.Hand()                    ###3
    M.Pos2ArmUp()               ###4  Point 2
    M.Pos2_to_base()            ###5
    M.UnHand()                  ###6
    M.BaseArmUp()               ###7
###_____B
    M.Base_to_Pos3()                   ###1
    M.Pos3ArmDown()                    ###2
    M.Hand()                           ###3
    M.Pos3ArmUp()                      ###4 Point 3
    M.Pos3_to_base()                   ###5
    M.UnHand()                         ###6
    M.BaseArmUp()                      ###7
###_____Finish
    M.UnHand()              ###1
    M.BaseForFinger()       ###2
    M.Hand()                ###3
    M.Base_to_Final()       ###4  Point Finished Goods
    M.Home()                ###6 
    M.UnHand()              ###1
####################################################2
def RBG():
###########
###____R
    M.UnHand()           ###1  
    M.Base_to_Pos1()     ###2     
    M.Pos1ArmDown()
    M.Hand()             ###3 
    M.Pos1ArmUp()        ###4  Point 1
    M.Pos1_to_base()     ###5      
    M.UnHand()           ###6
###_____G
    M.Base_to_Pos3()                   ###1
    M.Pos3ArmDown()                    ###2
    M.Hand()                           ###3
    M.Pos3ArmUp()                      ###4 Point 3
    M.Pos3_to_base()                   ###5
    M.UnHand()                         ###6
    M.BaseArmUp()                      ###7
    
###____B
    M.Base_to_Pos2()            ###1
    M.Pos2ArmDown()             ###2
    M.Hand()                    ###3
    M.Pos2ArmUp()               ###4  Point 2
    M.Pos2_to_base()            ###5
    M.UnHand()                  ###6
    M.BaseArmUp()               ###7
###_____Finish
    M.UnHand()              ###1
    M.BaseForFinger()       ###2
    M.Hand()                ###3
    M.Base_to_Final()       ###4  Point Finished Goods
    M.Home()                ###6 
    M.UnHand()              ###1
##################################################3
def BRG():
##########    
###____R
    M.Base_to_Pos2()            ###1
    M.Pos2ArmDown()             ###2
    M.Hand()                    ###3
    M.Pos2ArmUp()               ###4  Point 2
    M.Pos2_to_base()            ###5
    M.UnHand()                  ###6
    M.BaseArmUp()               ###7
###_____G
    M.Base_to_Pos3()                   ###1
    M.Pos3ArmDown()                    ###2
    M.Hand()                           ###3
    M.Pos3ArmUp()                      ###4 Point 3
    M.Pos3_to_base()                   ###5
    M.UnHand()                         ###6
    M.BaseArmUp()                      ###7
###____B
    M.UnHand()           ###1  
    M.Base_to_Pos1()     ###2     
    M.Pos1ArmDown()
    M.Hand()             ###3 
    M.Pos1ArmUp()        ###4  Point 1
    M.Pos1_to_base()     ###5      
    M.UnHand()           ###6
###_____Finish 
    M.UnHand()              ###1
    M.BaseForFinger()       ###2
    M.Hand()                ###3
    M.Base_to_Final()       ###4  Point Finished Goods
    M.Home()                ###6 
    M.UnHand()              ###1
##################################################4
def BGR():
###########
##_____R
    M.Base_to_Pos3()                   ###1
    M.Pos3ArmDown()                    ###2
    M.Hand()                           ###3
    M.Pos3ArmUp()                      ###4 Point 3
    M.Pos3_to_base()                   ###5
    M.UnHand()                         ###6
    M.BaseArmUp()                      ###7
###____G
    M.Base_to_Pos2()            ###1
    M.Pos2ArmDown()             ###2
    M.Hand()                    ###3
    M.Pos2ArmUp()               ###4  Point 2
    M.Pos2_to_base()            ###5
    M.UnHand()                  ###6
    M.BaseArmUp()               ###7
###____B
    M.UnHand()           ###1  
    M.Base_to_Pos1()     ###2     
    M.Pos1ArmDown()
    M.Hand()             ###3 
    M.Pos1ArmUp()        ###4  Point 1
    M.Pos1_to_base()     ###5      
    M.UnHand()           ###6
###_____Finish 
    M.UnHand()              ###1
    M.BaseForFinger()       ###2
    M.Hand()                ###3
    M.Base_to_Final()       ###4  Point Finished Goods
    M.Home()                ###6 
    M.UnHand()              ###1
####################################################5
def GBR():
##########
##_____R
    M.Base_to_Pos3()                   ###1
    M.Pos3ArmDown()                    ###2
    M.Hand()                           ###3
    M.Pos3ArmUp()                      ###4 Point 3
    M.Pos3_to_base()                   ###5
    M.UnHand()                         ###6
    M.BaseArmUp()                      ###7
###____G
    M.UnHand()           ###1  
    M.Base_to_Pos1()     ###2     
    M.Pos1ArmDown()
    M.Hand()             ###3 
    M.Pos1ArmUp()        ###4  Point 1
    M.Pos1_to_base()     ###5      
    M.UnHand()           ###6
###_____B 
    M.Base_to_Pos2()            ###1
    M.Pos2ArmDown()             ###2
    M.Hand()                    ###3
    M.Pos2ArmUp()               ###4  Point 2
    M.Pos2_to_base()            ###5
    M.UnHand()                  ###6
    M.BaseArmUp()               ###7
###_____Finish 
    M.UnHand()              ###1
    M.BaseForFinger()       ###2
    M.Hand()                ###3
    M.Base_to_Final()       ###4  Point Finished Goods
    M.Home()                ###6 
    M.UnHand()              ###1
#######################################################6
def GRB():
##########
###____R
    M.Base_to_Pos2()            ###1
    M.Pos2ArmDown()             ###2
    M.Hand()                    ###3
    M.Pos2ArmUp()               ###4  Point 2
    M.Pos2_to_base()            ###5
    M.UnHand()                  ###6
    M.BaseArmUp()               ###7
###____G
    M.UnHand()           ###1  
    M.Base_to_Pos1()     ###2     
    M.Pos1ArmDown()
    M.Hand()             ###3 
    M.Pos1ArmUp()        ###4  Point 1
    M.Pos1_to_base()     ###5      
    M.UnHand()           ###6
###_____B 
    M.Base_to_Pos3()                   ###1
    M.Pos3ArmDown()                    ###2
    M.Hand()                           ###3
    M.Pos3ArmUp()                      ###4 Point 3
    M.Pos3_to_base()                   ###5
    M.UnHand()                         ###6
    M.BaseArmUp()                      ###7
###_____Finish 
    M.UnHand()              ###1
    M.BaseForFinger()       ###2
    M.Hand()                ###3
    M.Base_to_Final()       ###4  Point Finished Goods
    M.Home()                ###6 
    M.UnHand()              ###1