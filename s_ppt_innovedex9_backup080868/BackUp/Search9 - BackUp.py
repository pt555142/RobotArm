# pub_json.py
# Publisher ที่ส่งข้อความ JSON ออกไปพร้อมกับ topic
# custom_model_detection.py
# ใช้โมเดล custom (best.pt) พร้อมกำหนดความมั่นใจขั้นต่ำที่จะแสดงผล

class RobotEye :
    
    def __init__(self,see=0.75) :
        self.see = see
        print (f' กำลังจะ เชคสี ของ Donus ที่วางอยู่ที่พื้น นะคับ เจ้านาย จัดแสง ให้ดี ๆ โดยใช้ความเชื่อมั่น  = {see} ')
    
    def eye (self):
        import cv2
        import time
        from ultralytics import YOLO
        #เรียกใช้บริการ OpenCV เพื่อดึงรูปจากกล้อง Web CAM เป็นเลข 0 หมายถึงกล้องภายนอก
        cap = cv2.VideoCapture(1)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
        # โหลดโมเดลที่ฝึกเอง (เช่นจาก Roboflow, PyTorch ฯลฯ)
        model_b = YOLO("bluebest.pt")
        model_g = YOLO("greenbest.pt")
        model_r = YOLO("redbest.pt")
        # ✅ ค่าความมั่นใจ (confidence) ต่ำสุดที่ยอมให้แสดงผล (0.0–1.0)
        CONFIDENCE_THRESHOLD = float(self.see) #กำหนด ค่าความมั่นใจ
        while (cap.isOpened()):
        
            confb = 0.0
            confg = 0.0
            confr = 0.0
        
            ret, frame = cap.read()
            if ret == True :
                #------------------ถ้าตรวจพบว่าเป็น Blue จะลงไปทำบรรทัดที่ -------------------------------   
                results_b = model_b(frame)[0]
                for box in results_b.boxes :
                    confb = float(box.conf)  # อ่านค่าความมั่นใจ (confidence score) มาจาก Model AI
                    if confb < CONFIDENCE_THRESHOLD :      #เปรียบเทียบค่าความมั่นใจของสี Blue ถ้ามันน้อย ให้หยิบ Model Green มาเชค ต่อไป
                        
                        print(f"ค่าความเชื่อมั่น_จากการ Loop Check ของสีน้ำเงิน_1= ",{confb},"สีเขียว= ",{confg},"สีแดง=",{confr})
                        time.sleep(0.15)
                        x1, y1, x2, y2 = map(int, box.xyxy[0]) #ผลลัพธ์ที่ได้จาก Model จะให้ กรอบ สี่เหลี่ยมครอบวัตถุที่ ตรวจพบ
                        cls_id = int(box.cls[0])
                        label = model_b.names[cls_id]
                        colorb = (255, 0, 0)  # น้ำเงิน
                        # วาดกรอบกล่อง
                        cv2.rectangle(frame, (x1, y1), (x2, y2), colorb, 2)
                        ##สร้างข้อความรวมชื่อ + confidence เช่น "cat 0.87"
                        text = f"{label} {confb:.2f}"
                        #วาด label บนภาพ
                        cv2.putText(frame, text, (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, colorb, 2)
                        break

                    
                    s = 'B' # ค่าที่ส่งออก เมื่อ มั่นใจว่า เป็นสีน้ำเงิน จริงๆ
                    print(f"มั่นใจว่าใช่สิ่งของที่ ค้นหา = {confb} เป็นชิ้นงาน {s}.....")
                    print(f"เห็น Donus สีน้ำเงิน มั่นใจ = {confb}")
                    print(f"เห็น Donus สีน้ำเงิน มั่นใจ = {confb}")
                    print(f"เห็น Donus สีน้ำเงิน มั่นใจ = {confb}")
                    print(f"เห็น Donus สีน้ำเงิน มั่นใจ = {confb}")
                    print(f"เห็น Donus สีน้ำเงิน มั่นใจ = {confb}")
                    time.sleep(1)
                    cap.release()         
                    cv2.destroyAllWindows()

                results_g = model_g(frame)[0]
                for box in results_g.boxes :
                    confg = float(box.conf)  # อ่านค่าคามมั่นใจ (confidence score) มาจาก Model AI
                    if confg < CONFIDENCE_THRESHOLD :   #เปรียบเทียบค่าความมั่นใจของสี Green ถ้ามันน้อย ให้หยิบ Model Red มาเชค ต่อไป
                        
                        print(f"ค่าความเชื่อมั่น_จากการ Loop Check ของสีน้ำเงิน_1= ",{confb},"สีเขียว= ",{confg},"สีแดง=",{confr})
                        time.sleep(0.15)
                        x1, y1, x2, y2 = map(int, box.xyxy[0]) #ผลลัพธ์ที่ได้จาก Model จะให้ กรอบ สี่เหลี่ยมครอบวัตถุที่ ตรวจพบ
                        cls_id = int(box.cls[0])
                        label = model_g.names[cls_id]
                        colorg = (0, 255, 0)  # น้ำเงิน
                        # วาดกรอบกล่อง
                        cv2.rectangle(frame, (x1, y1), (x2, y2), colorg, 2)
                        ##สร้างข้อความรวมชื่อ + confidence เช่น "cat 0.87"
                        text = f"{label} {confg:.2f}"
                        #วาด label บนภาพ
                        cv2.putText(frame, text, (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, colorg, 2)
                        break

                    s = 'G' # ค่าที่ส่งออก เมื่อ มั่นใจว่า เป็นสีน้ำเงิน จริงๆ
                    print(f"มั่นใจว่าใช่สิ่งของที่ ค้นหา = {confg} เป็นชิ้นงาน {s}.....")
                    print(f"เห็น Donus สีเขียว มั่นใจ = {confg}")
                    print(f"เห็น Donus สีเขียว มั่นใจ = {confg}")
                    print(f"เห็น Donus สีเขียว มั่นใจ = {confg}")
                    print(f"เห็น Donus สีเขียว มั่นใจ = {confg}")
                    print(f"เห็น Donus สีเขียว มั่นใจ = {confg}")
                    time.sleep(1)
                    cap.release()         
                    cv2.destroyAllWindows()

                results_r = model_r(frame)[0]
                for box in results_r.boxes :
                    confr = float(box.conf)  # อ่านค่าความมั่นใจ (confidence score) มาจาก Model AI 
                    if confr < CONFIDENCE_THRESHOLD :   #เปรียบเทียบค่าความมั่นใจของสี Green ถ้ามันน้อย ให้หยิบ Model Red มาเชค ต่อไป   
                                    
                        print(f"ค่าความเชื่อมั่น_จากการ Loop Check ของสีน้ำเงิน_1= ",{confb},"สีเขียว= ",{confg},"สีแดง=",{confr})
                        time.sleep(0.15)
                        x1, y1, x2, y2 = map(int, box.xyxy[0]) #ผลลัพธ์ที่ได้จาก Model จะให้ กรอบ สี่เหลี่ยมครอบวัตถุที่ ตรวจพบ
                        cls_id = int(box.cls[0])
                        label = model_r.names[cls_id]
                        colorr = (0, 0, 255)  # สีแดง
                        # วาดกรอบกล่อง
                        cv2.rectangle(frame, (x1, y1), (x2, y2), colorr, 2)
                        ##สร้างข้อความรวมชื่อ + confidence เช่น "cat 0.87"
                        text = f"{label} {confr:.2f}"
                        #วาด label บนภาพ
                        cv2.putText(frame, text, (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, colorr, 2)
                        break

                    
                    s = 'R' # ค่าที่ส่งออก เมื่อ มั่นใจว่า เป็นสีแดง จริงๆ
                    print(f"มั่นใจว่าใช่สิ่งของที่ ค้นหา = {confr} เป็นชิ้นงาน {s}.....")
                    print(f"เห็น Donus สีแดง มั่นใจ = {confr}")
                    print(f"เห็น Donus สีแดง มั่นใจ = {confr}")
                    print(f"เห็น Donus สีแดง มั่นใจ = {confr}")
                    print(f"เห็น Donus สีแดง มั่นใจ = {confr}")
                    time.sleep(1)
                    cap.release()         
                    cv2.destroyAllWindows()
                                        
            cv2.imshow("Frame for Search Donus", frame)
            if cv2.waitKey(1) & 0xFF == ord('q') : #or s == 'B' or s == 'G' or s == 'R' :
                break    
            
        time.sleep(2)
        cap.release()         
        cv2.destroyAllWindows()
        return s
