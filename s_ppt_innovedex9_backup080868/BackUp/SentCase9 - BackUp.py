from SawPosition9 import *
from RobotArm9 import *
import json

# ได้ค่าจากกล้อง
switch = SeeCase.case()
print(f"📦 ได้ค่า switch = {switch}")
print(f"📦 ได้ค่า switch = {switch}")
print(f"📦 ได้ค่า switch = {switch}")
print(f"📦 ได้ค่า switch = {switch}")
print(f"📦 ได้ค่า switch = {switch}")
print(f"📦 ได้ค่า switch = {switch}")
print(f"📦 ได้ค่า switch = {switch}")

# เขียนลงไฟล์ JSON
with open("data.json", "w") as f:
    json.dump({"switch": switch}, f)

print("✅ บันทึกข้อมูลลงไฟล์ data.json สำเร็จ")