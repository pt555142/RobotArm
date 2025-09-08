import cv2

for i in range(5):
    cap = cv2.VideoCapture(i)
    if cap.read()[0]:
        print(f"✅ กล้องเปิดได้ที่ index: {i}")
        cap.release()
    else:
        print(f"❌ กล้องเปิดไม่ได้ที่ index: {i}")