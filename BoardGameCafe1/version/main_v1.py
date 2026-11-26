"""
โปรแกรมจัดการร้านบอร์ดเกม (Board Game Cafe Manager) - เวอร์ชัน 1
ฟีเจอร์: แสดงเมนูหลักแบบวนซ้ำ และตรวจสอบการเลือกเมนูเบื้องต้น
"""


def show_menu():
    """แสดงรายการเมนูหลักบนหน้าจอเทอร์มินัล"""
    print("\n" + "=" * 45)
    print("   ระบบจัดการร้านบอร์ดเกม (Board Game Cafe)")
    print("=" * 45)
    print("1) เพิ่มรายการบอร์ดเกมใหม่")
    print("2) ดูคลังบอร์ดเกมทั้งหมด")
    print("3) เปิดโต๊ะเล่นเกม / ยืมบอร์ดเกม")
    print("4) เช็กบิลและคืนบอร์ดเกม")
    print("5) ดูประวัติการเปิดโต๊ะทั้งหมด")
    print("6) สรุปรายงานประจำวันและบันทึกไฟล์")
    print("0) ออกจากโปรแกรม")
    print("=" * 45)
    return True


def handle_menu_choice(choice):
    """ตรวจสอบตัวเลือกเมนูที่ผู้ใช้พิมพ์เข้ามาและแสดงสถานะ"""
    if choice == "1":
        print(">> [อยู่ระหว่างพัฒนา] หน้าเพิ่มรายการบอร์ดเกม")
        return True
    elif choice == "2":
        print(">> [อยู่ระหว่างพัฒนา] หน้าดูคลังบอร์ดเกม")
        return True
    elif choice == "3":
        print(">> [อยู่ระหว่างพัฒนา] หน้าเปิดโต๊ะเล่นเกม")
        return True
    elif choice == "4":
        print(">> [อยู่ระหว่างพัฒนา] หน้าเช็กบิลและคืนเกม")
        return True
    elif choice == "5":
        print(">> [อยู่ระหว่างพัฒนา] หน้าดูประวัติการเปิดโต๊ะ")
        return True
    elif choice == "6":
        print(">> [อยู่ระหว่างพัฒนา] หน้าสรุปรายงานประจำวัน")
        return True
    elif choice == "0":
        print("ปิดโปรแกรมเรียบร้อย ขอบคุณที่ใช้งานครับ")
        return False
    else:
        print("!! ไม่มีเมนูนี้ กรุณาพิมพ์ตัวเลข 0 ถึง 6 เท่านั้น")
        return True


def main():
    """ฟังก์ชันหลักสำหรับวนลูปรับคำสั่งจากผู้ใช้"""
    is_running = True
    while is_running:
        show_menu()
        choice = input("เลือกเมนูที่ต้องการ (0-6): ").strip()
        is_running = handle_menu_choice(choice)
    return 0


if __name__ == "__main__":
    main()
