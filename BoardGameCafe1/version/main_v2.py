"""
โปรแกรมจัดการร้านบอร์ดเกม - เวอร์ชัน 2
ฟีเจอร์: เพิ่มโครงสร้างเก็บข้อมูล list ของ dict และฟังก์ชันรับค่าแบบป้องกันการกรอกผิด
"""


def read_non_empty_text(prompt):
    """รับข้อความจากผู้ใช้ โดยห้ามเว้นว่าง"""
    while True:
        text = input(prompt).strip()
        if text == "":
            print("!! ห้ามเว้นว่าง กรุณากรอกข้อมูลใหม่อีกครั้ง")
            continue
        return text


def read_positive_int(prompt):
    """รับค่าจำนวนเต็มที่มากกว่า 0 โดยดักจับการพิมพ์ตัวอักษร"""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("!! กรุณากรอกเป็นตัวเลขจำนวนเต็มเท่านั้น")
            continue
        if value <= 0:
            print("!! ตัวเลขต้องมากกว่า 0")
            continue
        return value


def create_initial_data():
    """สร้างโครงสร้างข้อมูลเริ่มต้นแบบ dict ที่มี list ซ้อนอยู่"""
    data = {
        "rate_per_hour": 40.0,
        "games": [],
        "sessions": []
    }
    return data


def add_board_game(data):
    """รับข้อมูลบอร์ดเกมใหม่และบันทึกลงในรายการ games"""
    print("\n--- เพิ่มรายการบอร์ดเกมใหม่ ---")
    game_id = f"BG{len(data['games']) + 1:03d}"
    name = read_non_empty_text("ชื่อบอร์ดเกม: ")
    category = read_non_empty_text("หมวดหมู่ (เช่น ปาร์ตี้, วางแผน, สืบสวน): ")
    qty = read_positive_int("จำนวนกล่องทั้งหมดที่มี: ")

    new_game = {
        "id": game_id,
        "name": name,
        "category": category,
        "total_qty": qty,
        "available_qty": qty
    }
    data["games"].append(new_game)
    print(f">> เพิ่มเกม '{name}' (รหัส {game_id}) จำนวน {qty} กล่องสำเร็จ")
    return new_game


def list_board_games(data):
    """แสดงรายการบอร์ดเกมทั้งหมดในร้าน"""
    print("\n--- คลังบอร์ดเกมทั้งหมด ---")
    games = data["games"]
    if len(games) == 0:
        print("ยังไม่มีข้อมูลบอร์ดเกมในระบบ")
        return 0

    print(f"{'ID':<7} {'ชื่อเกม':<25} {'หมวดหมู่':<15} {'พร้อมเล่น/ทั้งหมด'}")
    print("-" * 65)
    for g in games:
        stock_text = f"{g['available_qty']}/{g['total_qty']}"
        print(f"{g['id']:<7} {g['name']:<25} {g['category']:<15} {stock_text}")
    return len(games)


def main():
    """ฟังก์ชันหลักสำหรับรันโปรแกรมเวอร์ชัน 2"""
    data = create_initial_data()
    while True:
        print("\n=== ระบบจัดการร้านบอร์ดเกม (v2) ===")
        print("1) เพิ่มบอร์ดเกมใหม่")
        print("2) ดูคลังบอร์ดเกม")
        print("0) ออกจากโปรแกรม")
        choice = input("เลือกเมนู: ").strip()

        if choice == "1":
            add_board_game(data)
        elif choice == "2":
            list_board_games(data)
        elif choice == "0":
            print("ออกจากโปรแกรมเรียบร้อย")
            break
        else:
            print("!! เมนูไม่ถูกต้อง กรุณาเลือก 0-2")
    return 0


if __name__ == "__main__":
    main()
