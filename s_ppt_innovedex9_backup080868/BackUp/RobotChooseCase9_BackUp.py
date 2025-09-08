#3..... File นี้เป็น File สำดับที่ 3  ซึ่งบรรจุ หน้าที่ทำงานไว้ 6 หน้าที่ รองรับ ว่าจะเลือกหน้าที่ใด ให้ ทำงาน

from RobotPath9 import *
from RobotArm9 import *
import time

M = Move()
#####################################################1
def RGB():  # จุดที่ 1 เป็น Red จุดที่ 2 เป็น Green และจุดสุดท้ายเป็น Blue  (หุ่นจะหยิบ Red Green และ Blue เรียงกันไปโดยลำดับ
###____R
    M.UnHand()              ###1  
    M.Base_to_Pos1()        ###2
    M.Pos1ArmDown()         ###3
    M.Hand()                ###4
    M.Pos1ArmUp()           ###5  Point 1
    M.Pos1_to_base()        ###6      
    M.BaseArmDown()         ###7
    M.UnHand()              ###8
    M.BaseArmUp()           ###9
###____G
    M.UnHand()                  ###1
    M.Base_to_Pos2()            ###2
    M.Pos2ArmDown()             ###3
    M.Hand()                    ###4
    M.Pos2ArmUp()               ###5  Point 2
    M.Pos2_to_base()            ###6
    M.BaseArmDown()             ###7
    M.UnHand()                  ###8
    M.BaseArmUp()               ###9
##_____B
    M.UnHand()                      ###1
    M.Base_to_Pos3()                ###2
    M.Pos3ArmDown()                 ###3
    M.Hand()                        ###4
    M.Pos3ArmUp()                   ###5 Point 3
    M.Pos3_to_base()                ###6
    M.BaseArmDown()                 ###7
    M.UnHand()                      ###8
    M.BaseArmUp()                   ###9
##_____Finish
    M.UnHand()              ###1
    M.BaseArmDown()         ###2
    M.Hand()                ###3
    M.BaseArmUp()           ###4   Final
    M.Base_to_Final()       ###5
    M.FinalArmDown()        ###6
    M.UnHand()              ###7
    M.FinalArmUp()          ###8
    
    
####################################################2
def RBG():
###____R
    M.UnHand()              ###1  
    M.Base_to_Pos1()        ###2  
    M.Pos1ArmDown()         ###3  
    M.Hand()                ###4  
    M.Pos1ArmUp()           ###5  Point 1
    M.Pos1_to_base()        ###6        
    M.BaseArmDown()         ###7  
    M.UnHand()              ###8  
    M.BaseArmUp()           ###9  
##_____G
    M.UnHand()                      ###1
    M.Base_to_Pos3()                ###2
    M.Pos3ArmDown()                 ###3
    M.Hand()                        ###4
    M.Pos3ArmUp()                   ###5 Point 3
    M.Pos3_to_base()                ###6
    M.BaseArmDown()                 ###7
    M.UnHand()                      ###8
    M.BaseArmUp()                   ###9
###____B
    M.UnHand()                  ###1
    M.Base_to_Pos2()            ###2
    M.Pos2ArmDown()             ###3
    M.Hand()                    ###4
    M.Pos2ArmUp()               ###5  Point 2
    M.Pos2_to_base()            ###6
    M.BaseArmDown()             ###7
    M.UnHand()                  ###8
    M.BaseArmUp()               ###9
    
    ##_____Finish
    M.UnHand()              ###1
    M.BaseArmDown()         ###2
    M.Hand()                ###3
    M.BaseArmUp()           ###4   Final
    M.Base_to_Final()       ###5
    M.FinalArmDown()        ###6
    M.UnHand()              ###7
    M.FinalArmUp()          ###8

##################################################3
def BRG():
###____R
    M.UnHand()                  ###1
    M.Base_to_Pos2()            ###2
    M.Pos2ArmDown()             ###3
    M.Hand()                    ###4
    M.Pos2ArmUp()               ###5  Point 2
    M.Pos2_to_base()            ###6
    M.BaseArmDown()             ###7
    M.UnHand()                  ###8
    M.BaseArmUp()               ###9
##_____G
    M.UnHand()                      ###1
    M.Base_to_Pos3()                ###2
    M.Pos3ArmDown()                 ###3
    M.Hand()                        ###4
    M.Pos3ArmUp()                   ###5 Point 3
    M.Pos3_to_base()                ###6
    M.BaseArmDown()                 ###7
    M.UnHand()                      ###8
    M.BaseArmUp()                   ###9
###____B
    M.UnHand()              ###1  
    M.Base_to_Pos1()        ###2  
    M.Pos1ArmDown()         ###3  
    M.Hand()                ###4  
    M.Pos1ArmUp()           ###5  Point 1
    M.Pos1_to_base()        ###6        
    M.BaseArmDown()         ###7  
    M.UnHand()              ###8  
    M.BaseArmUp()           ###9  
    ##_____Finish 
    M.UnHand()              ###1
    M.BaseArmDown()         ###2
    M.Hand()                ###3
    M.BaseArmUp()           ###4   Final
    M.Base_to_Final()       ###5
    M.FinalArmDown()        ###6
    M.UnHand()              ###7
    M.FinalArmUp()          ###8
##################################################4
def BGR():
##_____R
    M.UnHand()                      ###1
    M.Base_to_Pos3()                ###2
    M.Pos3ArmDown()                 ###3
    M.Hand()                        ###4
    M.Pos3ArmUp()                   ###5 Point 3
    M.Pos3_to_base()                ###6
    M.BaseArmDown()                 ###7
    M.UnHand()                      ###8
    M.BaseArmUp()                   ###9
###____G
    M.UnHand()                  ###1
    M.Base_to_Pos2()            ###2
    M.Pos2ArmDown()             ###3
    M.Hand()                    ###4
    M.Pos2ArmUp()               ###5  Point 2
    M.Pos2_to_base()            ###6
    M.BaseArmDown()             ###7
    M.UnHand()                  ###8
    M.BaseArmUp()               ###9
    ###____B
    M.UnHand()              ###1  
    M.Base_to_Pos1()        ###2  
    M.Pos1ArmDown()         ###3  
    M.Hand()                ###4  
    M.Pos1ArmUp()           ###5  Point 1
    M.Pos1_to_base()        ###6        
    M.BaseArmDown()         ###7  
    M.UnHand()              ###8  
    M.BaseArmUp()           ###9   
    ##_____Finish 
    M.UnHand()              ###1
    M.BaseArmDown()         ###2
    M.Hand()                ###3
    M.BaseArmUp()           ###4   Final
    M.Base_to_Final()       ###5
    M.FinalArmDown()        ###6
    M.UnHand()              ###7
    M.FinalArmUp()          ###8
    
####################################################5
def GBR():
##_____R
    M.UnHand()                      ###1
    M.Base_to_Pos3()                ###2
    M.Pos3ArmDown()                 ###3
    M.Hand()                        ###4
    M.Pos3ArmUp()                   ###5 Point 3
    M.Pos3_to_base()                ###6
    M.BaseArmDown()                 ###7
    M.UnHand()                      ###8
    M.BaseArmUp()                   ###9
    ###____G
    M.UnHand()              ###1  
    M.Base_to_Pos1()        ###2  
    M.Pos1ArmDown()         ###3  
    M.Hand()                ###4  
    M.Pos1ArmUp()           ###5  Point 1
    M.Pos1_to_base()        ###6        
    M.BaseArmDown()         ###7  
    M.UnHand()              ###8  
    M.BaseArmUp()           ###9  
##_____B 
    M.UnHand()                  ###1
    M.Base_to_Pos2()            ###2
    M.Pos2ArmDown()             ###3
    M.Hand()                    ###4
    M.Pos2ArmUp()               ###5  Point 2
    M.Pos2_to_base()            ###6
    M.BaseArmDown()             ###7
    M.UnHand()                  ###8
    M.BaseArmUp()               ###9
##_____Finish 
    M.UnHand()              ###1
    M.BaseArmDown()         ###2
    M.Hand()                ###3
    M.BaseArmUp()           ###4   Final
    M.Base_to_Final()       ###5
    M.FinalArmDown()        ###6
    M.UnHand()              ###7
    M.FinalArmUp()          ###8

#######################################################6
def GRB():
###____R
    M.UnHand()                  ###1
    M.Base_to_Pos2()            ###2
    M.Pos2ArmDown()             ###3
    M.Hand()                    ###4
    M.Pos2ArmUp()               ###5  Point 2
    M.Pos2_to_base()            ###6
    M.BaseArmDown()             ###7
    M.UnHand()                  ###8
    M.BaseArmUp()               ###9
    ###____G
    M.UnHand()              ###1  
    M.Base_to_Pos1()        ###2  
    M.Pos1ArmDown()         ###3  
    M.Hand()                ###4  
    M.Pos1ArmUp()           ###5  Point 1
    M.Pos1_to_base()        ###6        
    M.BaseArmDown()         ###7  
    M.UnHand()              ###8  
    M.BaseArmUp()           ###9   
##_____B 
    M.UnHand()                      ###1
    M.Base_to_Pos3()                ###2
    M.Pos3ArmDown()                 ###3
    M.Hand()                        ###4
    M.Pos3ArmUp()                   ###5 Point 3
    M.Pos3_to_base()                ###6
    M.BaseArmDown()                 ###7
    M.UnHand()                      ###8
    M.BaseArmUp()                   ###9
##_____Finish 
    M.UnHand()              ###1
    M.BaseArmDown()         ###2
    M.Hand()                ###3
    M.FinishMove()      ###6
    M.UnHand()              ###7
    M.FinalArmUp()          ###8
    