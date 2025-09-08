import tkinter as tk
import subprocess
import os
import threading

def run_sequence():
    # เปิด test7.py ด้วย PowerShell และรอให้ปิดตัว
    first_script = r'd:\ds_ppt_innovedex9\SentCase9.py'
    second_script = r'd:\ds_ppt_innovedex9\RobotMain9.py'

    try:
        print("🔵 กำลังรัน SentCase9.py...")
        process = subprocess.Popen(['powershell', '-Command', f'python "{first_script}"'])
        process.wait()
        print("✅ SentCase9.py ปิดตัวลงแล้ว")

        print("🟢 เปิด RobotMain9.py ต่อ...")
        subprocess.Popen(['powershell', '-Command', f'python "{second_script}"'])

    except Exception as e:
        print(f"❌ เกิดข้อผิดพลาด: {e}")

def on_run_click():
    # ใช้ threading เพื่อไม่ให้ Tkinter GUI ค้าง
    threading.Thread(target=run_sequence).start()

# สร้าง GUI ด้วย Tkinter
root = tk.Tk()
root.title("ทีมลูกแม่รำเพย")
root.geometry("500x250")

run_button = tk.Button(root, text="Run", font=("Arial", 18), command=on_run_click,bg='green',fg='yellow')
run_button.pack(pady=80)

root.mainloop()
