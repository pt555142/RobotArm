#2.....File นี้ จะเป็น File ส่วนที่ 2 ซึ่งเป็น File ออกแบบการเคลื่อนไหวของหุ่น ในแต่ละข้อต่อให้สัมพันธ์กับภารกิจของหุ่นที่ได้รับมอบหมายมา

from RobotArm9 import *
robot = RobotArm()
class Move():

    def __init__(self):
        print("้แขนกลกำลังจะเคลื่อนที่แสดงกริยา ตาม ภารกิจที่ได้รับมอบหมาย")
        #--------------------------------------
        #--------------------------------------1
    def Base_to_Pos1(self):        
        robot.goto(0,120,80,90)
        robot.goto(180,120,80,90)
        print('หมุุนแขน จาก Base  ไป จุดที่ 1')
        time.sleep(1)
        
    def Pos1_to_base(self):        
        robot.goto(180,120,80,90)
        robot.goto(0,120,80,90)
        print('หมุุนแขน  จาก จุดที่ 1 ไป Base ')
        time.sleep(1)
        
        #----------------------------------------2
        
    def Base_to_Pos2(self):        
        robot.goto(0,120,80,90)
        robot.goto(135,130,80,90)
        print('หมุุนแขน  จาก จุดที่ Base ไป จุดที่ 2 ')
        time.sleep(1)
        
    def Pos2_to_base(self):         
        robot.goto(135,120,80,90)
        robot.goto(0,120,80,90)
        print('หมุุนแขน  จาก จุดที่ 2 ไป Base ')
        time.sleep(1)
        
        #------------------------------------------3
    def Base_to_Pos3(self):        
        robot.goto(0,120,80,90)
        robot.goto(45,120,80,90)
        print('หมุุนแขน  จาก จุดที่ Base ไป จุดที่ 3 ')
        time.sleep(1)
        
        
    def Pos3_to_base(self):         
        robot.goto(45,120,80,90)
        robot.goto(0,120,80,90)
        print('หมุุนแขน  จาก จุดที่ 3 ไป Base ')
        time.sleep(1)
        
        
        #------------------------------------------B
        
    def Base_to_Final(self):        
        robot.goto(0,120,80,90)
        robot.goto(90,120,80,90)
        print('หมุุนแขน  จาก จุดที่ ฺBase ไป Final ')
        time.sleep(1)
        
    def Final_to_Base(self):         
        robot.goto(90,120,80,90)
        robot.goto(0,120,80,90)
        print('หมุุนแขน  จาก จุด ฺFinal ไป Base ')
        time.sleep(1)
        #------------------------------------------F
        
    def Final_to_Pos1(self):        
        robot.goto(90,120,80,90)
        robot.goto(180,120,80,90)
        print('หมุุนแขน  จาก จุด ฺFinal ไป จุดที่ 1 ')
        time.sleep(1)
        
    def Pos1_to_Final(self):        
        robot.goto(180,120,100,90)
        robot.goto(90,120,100,90)
        print('หมุุนแขน  จาก จุดที่ 1 ฺ ไป Final ')
        time.sleep(1)
        #------------------------------------------
        
    def Pos1ArmDown(self):        #-----------------------------------------------------------------------------
        robot.goto(180,120,80,90)
        robot.goto(180,120,80,0)
        robot.goto(180,20,180,90)
        robot.goto(180,20,180,0)
        robot.goto(180,20,120,30)
        print('กดแขนลง ณ จุดที่ 1')
        time.sleep(1)
        
    def Pos1ArmUp(self):        #-----------------------------------------------------------------------------
        robot.goto(180,20,170,0)
        robot.goto(180,120,170,0)
        print('ยกแขนขึ้น ณ จุดที่ 1')
        time.sleep(1)
        
    def Pos2ArmDown(self):        
        robot.goto(135,120,80,90)
        robot.goto(135,120,80,0)
        robot.goto(135,20,180,0)
        robot.goto(135,20,180,0)
        robot.goto(135,20,170,0)
        print('กดแขนลง ณ จุดที่ 2')
        time.sleep(1)
        
    def Pos2ArmUp(self):        #-----------------------------------------------------------------------------
        robot.goto(135,20,170,0)
        robot.goto(135,120,170,0)
        print('ยกแขนขึ้น ณ จุดที่ 2')
        time.sleep(1)


    def Pos3ArmDown(self):        
        robot.goto(45,120,80,90)
        robot.goto(45,120,80,0)
        robot.goto(45,20,180,0)
        robot.goto(45,20,180,0)
        robot.goto(45,20,165,30)
        print('กดแขนลง ณ จุดที่ 3')
        time.sleep(1)
        
    def Pos3ArmUp(self):        #-----------------------------------------------------------------------------
        robot.goto(45,20,170,0)
        robot.goto(45,120,170,0)
        print('ยกแขนขึ้น ณ จุดที่ 3')
        time.sleep(1)
        
    def BaseArmDown(self):        
        robot.goto(0,120,170,0)
        robot.goto(0,70,180,60)
        print('กดแขนลง ณ จุด Base')
        time.sleep(1)
        
    def BaseArmUp(self):
        robot.goto(0,70,180,45)
        robot.goto(0,120,170,0)
        print('ยกแขนขึ้น ณ จุดที่ Base')
        time.sleep(1)
        
    def FinalArmDown(self):    
        robot.goto(90,120,30,0)
        robot.goto(90,30,30,0)
        robot.goto(90,30,10,0)
        robot.goto(90,50,10,0)
        print('กดแขนลง ณ จุด Final')
        time.sleep(1)
            
    def FinalArmUp(self):
        robot.goto(90,50,10,0)
        robot.goto(90,30,10,0)
        robot.goto(90,30,30,0)
        robot.goto(90,120,30,0)
        print('ยกแขนขึ้น ณ จุด Final')
        time.sleep(1)
        
                
    def FinishMove(self):
        robot.goto(0,70,180,45)
        robot.goto(0,0,130,45)
        robot.goto(90,0,130,45)
        print('ยกแขนขึ้น ณ จุด Final')
        time.sleep(1)
        
    def Hand(self):        
        robot.closeHand()
        
    def UnHand(self):        
        robot.openHand()
        
    def Home(self):
        robot.goto(90,130,90,0)
        

        
        