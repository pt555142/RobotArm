from RobotChooseCase9 import *
import time
import json
import os

# รอให้ไฟล์ถูกสร้างขึ้น
while not os.path.exists("data.json"):
    print("⏳ รอให้ data.json ถูกสร้าง...")
    time.sleep(1)

# อ่านไฟล์ JSON
with open("data.json", "r") as f:
    data = json.load(f)

switch = data.get("switch", "non")
print(f"✅ อ่านค่า switch = {switch}")

# ทำงานตามค่าที่ได้
match switch:
    case "RGB":
        print("→ ภารกิจ: Red → Green → Blue")
        RGB()
    case "RBG":
        print("→ ภารกิจ: Red → Blue → Green")
        RBG()
    case "BGR":
        print("→ ภารกิจ: Blue → Green → Red")
        BGR()
    case "BRG":
        print("→ ภารกิจ: Blue → Red → Green")
        BRG()
    case "GBR":
        print("→ ภารกิจ: Green → Blue → Red")
        GBR()
    case "GRB":
        print("→ ภารกิจ: Green → Red → Blue")
        GRB()
    case _:
        print("⚠️ ไม่พบภารกิจที่ตรงกับค่า switch")
