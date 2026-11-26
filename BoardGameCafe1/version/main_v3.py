"""
โปรแกรมจัดการร้านบอร์ดเกม - เวอร์ชัน 3
ฟีเจอร์: บันทึกและโหลดข้อมูลจากไฟล์ JSON พร้อมจัดการข้อผิดพลาดเมื่อไฟล์หายหรือเสียหาย
"""

import json

DATA_FILE = "boardgame_data.json"


def create_default_data():
    """คืนค่าโครงสร้างข้อมูลเริ่มต้นเมื่อยังไม่มีไฟล์บันทึก"""
    return {
        "rate_per_hour": 40.0,
        "games": [],
        "sessions": []
    }


def load_data(filename):
    """โหลดข้อมูลจากไฟล์ JSON หากไฟล์หายหรือพังให้สร้างข้อมูลว่างแทน"""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
            if "games" not in data or "sessions" not in data:
                print("!! โครงสร้างไฟล์ไม่สมบูรณ์ เริ่มต้นด้วยข้อมูลว่าง")
                return create_default_data()
            print(f">> โหลดข้อมูลสำเร็จ (เกม {len(data['games'])} รายการ)")
            return data
    except FileNotFoundError:
        print(">> ไม่พบไฟล์ข้อมูลเดิม ระบบสร้างฐานข้อมูลใหม่ให้แล้ว")
        return create_default_data()
    except json.JSONDecodeError:
        print("!! ไฟล์ข้อมูลเสียหาย (JSON Error) เริ่มต้นใหม่ด้วยข้อมูลว่าง")
        return create_default_data()


def save_data(filename, data):
    """บันทึกข้อมูลทั้งหมดลงไฟล์ JSON"""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
        return True
    except OSError as err:
        print(f"!! บันทึกไฟล์ไม่สำเร็จ: {err}")
        return False


def read_non_empty_text(prompt):
    """รับข้อความที่ไม่เป็นค่าว่าง"""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("!! กรุณากรอกข้อมูล ห้ามเว้นว่าง")


def read_positive_int(prompt):
    """รับจำนวนเต็มบวกจากผู้ใช้"""
    while True:
        try:
            val = int(input(prompt).strip())
            if val > 0:
                return val
            print("!! ค่าต้องมากกว่า 0")
        except ValueError:
            print("!! กรุณากรอกตัวเลขจำนวนเต็ม")


def add_board_game(data):
    """เพิ่มบอร์ดเกมใหม่และบันทึกลงไฟล์ทันที"""
    print("\n--- เพิ่มบอร์ดเกมใหม่ ---")
    game_id = f"BG{len(data['games']) + 1:03d}"
    name = read_non_empty_text("ชื่อบอร์ดเกม: ")
    category = read_non_empty_text("หมวดหมู่เกม: ")
    qty = read_positive_int("จำนวนกล่องทั้งหมด: ")

    game = {
        "id": game_id,
        "name": name,
        "category": category,
        "total_qty": qty,
        "available_qty": qty
    }
    data["games"].append(game)
    save_data(DATA_FILE, data)
    print(f">> บันทึกเกม {name} ({game_id}) ลงไฟล์เรียบร้อย")
    return game


def list_board_games(data):
    """แสดงตารางรายการบอร์ดเกมทั้งหมด"""
    print("\n--- รายการบอร์ดเกมในคลัง ---")
    if not data["games"]:
        print("ยังไม่มีรายการเกมในระบบ")
        return 0
    print(f"{'ID':<7} {'Game Name':<25} {'Category':<15} {'Available'}")
    print("-" * 60)
    for g in data["games"]:
        print(f"{g['id']:<7} {g['name']:<25} {g['category']:<15} {g['available_qty']}/{g['total_qty']}")
    return len(data["games"])


def main():
    """ฟังก์ชันหลักสำหรับรันโปรแกรมเวอร์ชัน 3"""
    data = load_data(DATA_FILE)
    while True:
        print("\n=== ระบบจัดการร้านบอร์ดเกม (v3) ===")
        print("1) เพิ่มบอร์ดเกมใหม่")
        print("2) ดูคลังบอร์ดเกม")
        print("0) ออกจากโปรแกรม")
        choice = input("เลือกเมนู: ").strip()
        if choice == "1":
            add_board_game(data)
        elif choice == "2":
            list_board_games(data)
        elif choice == "0":
            save_data(DATA_FILE, data)
            print("บันทึกข้อมูลและออกจากโปรแกรมแล้ว")
            break
        else:
            print("!! เลือกเมนูไม่ถูกต้อง")
    return 0


if __name__ == "__main__":
    main()
