"""
โปรแกรมจัดการร้านบอร์ดเกม - เวอร์ชัน 4
ฟีเจอร์: เปิดโต๊ะเล่นเกม ยืมบอร์ดเกม (ตัดสต็อก) และเช็กบิลคิดเงินค่าชั่วโมง (คืนสต็อก)
"""

import json
from datetime import datetime

DATA_FILE = "boardgame_data.json"


def create_default_data():
    """สร้างโครงสร้างข้อมูลเริ่มต้น"""
    return {"rate_per_hour": 40.0, "games": [], "sessions": []}


def load_data(filename):
    """โหลดข้อมูลจากไฟล์ JSON"""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data
    except (FileNotFoundError, json.JSONDecodeError):
        print(">> สร้างไฟล์ฐานข้อมูลใหม่เริ่มต้น")
        return create_default_data()


def save_data(filename, data):
    """บันทึกข้อมูลลงไฟล์ JSON"""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
        return True
    except OSError:
        print("!! เกิดข้อผิดพลาดในการบันทึกไฟล์")
        return False


def read_non_empty_text(prompt):
    """รับข้อความไม่ให้เป็นค่าว่าง"""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("!! ห้ามเว้นว่าง")


def read_positive_int(prompt):
    """รับจำนวนเต็มมากกว่า 0"""
    while True:
        try:
            val = int(input(prompt).strip())
            if val > 0:
                return val
            print("!! ต้องมากกว่า 0")
        except ValueError:
            print("!! กรุณากรอกตัวเลขจำนวนเต็ม")


def read_positive_float(prompt):
    """รับตัวเลขทศนิยมมากกว่า 0 สำหรับจำนวนชั่วโมง"""
    while True:
        try:
            val = float(input(prompt).strip())
            if val > 0:
                return val
            print("!! จำนวนชั่วโมงต้องมากกว่า 0")
        except ValueError:
            print("!! กรุณากรอกตัวเลข")


def find_game_by_id(games, game_id):
    """ค้นหาข้อมูลเกมจากรหัสเกม คืนค่าเป็น dict หรือ None"""
    for game in games:
        if game["id"].upper() == game_id.upper():
            return game
    return None


def add_board_game(data):
    """เพิ่มบอร์ดเกมเข้าคลัง"""
    game_id = f"BG{len(data['games']) + 1:03d}"
    name = read_non_empty_text("ชื่อบอร์ดเกม: ")
    category = read_non_empty_text("หมวดหมู่: ")
    qty = read_positive_int("จำนวนกล่อง: ")
    game = {
        "id": game_id,
        "name": name,
        "category": category,
        "total_qty": qty,
        "available_qty": qty
    }
    data["games"].append(game)
    save_data(DATA_FILE, data)
    print(f">> เพิ่มเกม {name} ({game_id}) สำเร็จ")
    return game


def list_board_games(data):
    """แสดงรายการเกมในคลัง"""
    print("\n--- คลังบอร์ดเกม ---")
    if not data["games"]:
        print("ยังไม่มีข้อมูลเกม")
        return 0
    print(f"{'ID':<7} {'Name':<22} {'Category':<14} {'Available'}")
    print("-" * 55)
    for g in data["games"]:
        print(f"{g['id']:<7} {g['name']:<22} {g['category']:<14} {g['available_qty']}/{g['total_qty']}")
    return len(data["games"])


def open_table_session(data):
    """เปิดโต๊ะใหม่และตัดสต็อกบอร์ดเกมที่ลูกค้ายืม"""
    print("\n--- เปิดโต๊ะเล่นเกม ---")
    list_board_games(data)
    if not data["games"]:
        return None

    table_no = read_non_empty_text("หมายเลขโต๊ะ (เช่น T1, T2): ").upper()
    customer = read_non_empty_text("ชื่อลูกค้า: ")
    players = read_positive_int("จำนวนผู้เล่น (คน): ")
    game_id = read_non_empty_text("รหัสเกมที่ต้องการยืม (เช่น BG001): ").upper()

    game = find_game_by_id(data["games"], game_id)
    if game is None:
        print("!! ไม่พบรหัสเกมนี้ในระบบ")
        return None
    if game["available_qty"] <= 0:
        print(f"!! เกม '{game['name']}' ถูกยืมหมดแล้ว ไม่สามารถยืมได้")
        return None

    game["available_qty"] -= 1
    session_id = f"S{len(data['sessions']) + 1:03d}"
    session = {
        "session_id": session_id,
        "table_no": table_no,
        "customer": customer,
        "players": players,
        "game_id": game["id"],
        "game_name": game["name"],
        "hours": 0.0,
        "total_cost": 0.0,
        "status": "กำลังเล่น",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    data["sessions"].append(session)
    save_data(DATA_FILE, data)
    print(f">> เปิดโต๊ะ {table_no} (รหัส {session_id}) ยืมเกม {game['name']} เรียบร้อย")
    return session


def checkout_session(data):
    """เช็กบิลคิดค่าบริการตามจำนวนคนและชั่วโมง พร้อมคืนเกมเข้าคลัง"""
    print("\n--- เช็กบิลและคืนบอร์ดเกม ---")
    active = [s for s in data["sessions"] if s["status"] == "กำลังเล่น"]
    if not active:
        print("ไม่มีโต๊ะที่กำลังเล่นอยู่ในขณะนี้")
        return None

    for s in active:
        print(f"รหัส: {s['session_id']} | โต๊ะ: {s['table_no']} | ลูกค้า: {s['customer']} | เกม: {s['game_name']} ({s['players']} คน)")

    sid = read_non_empty_text("กรอกรหัสการเล่นที่ต้องการเช็กบิล (เช่น S001): ").upper()
    target = None
    for s in active:
        if s["session_id"] == sid:
            target = s
            break

    if target is None:
        print("!! ไม่พบรหัสโต๊ะที่กำลังเล่นอยู่")
        return None

    hours = read_positive_float("จำนวนชั่วโมงที่เล่น (เช่น 2 หรือ 2.5): ")
    rate = data.get("rate_per_hour", 40.0)
    cost = target["players"] * hours * rate

    target["hours"] = hours
    target["total_cost"] = cost
    target["status"] = "เช็กบิลแล้ว"

    game = find_game_by_id(data["games"], target["game_id"])
    if game is not None and game["available_qty"] < game["total_qty"]:
        game["available_qty"] += 1

    save_data(DATA_FILE, data)
    print(f">> เช็กบิลโต๊ะ {target['table_no']} เรียบร้อย | ยอดชำระ: {cost:,.2f} บาท (คืนเกมแล้ว)")
    return target


def main():
    """ฟังก์ชันหลักเวอร์ชัน 4"""
    data = load_data(DATA_FILE)
    while True:
        print("\n=== ระบบจัดการร้านบอร์ดเกม (v4) ===")
        print("1) เพิ่มบอร์ดเกมใหม่")
        print("2) ดูคลังบอร์ดเกม")
        print("3) เปิดโต๊ะเล่นเกม / ยืมเกม")
        print("4) เช็กบิลและคืนเกม")
        print("0) ออกจากโปรแกรม")
        choice = input("เลือกเมนู: ").strip()

        if choice == "1":
            add_board_game(data)
        elif choice == "2":
            list_board_games(data)
        elif choice == "3":
            open_table_session(data)
        elif choice == "4":
            checkout_session(data)
        elif choice == "0":
            print("ออกจากโปรแกรมแล้ว")
            break
        else:
            print("!! เมนูไม่ถูกต้อง")
    return 0


if __name__ == "__main__":
    main()
