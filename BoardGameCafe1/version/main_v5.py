"""
โปรแกรมจัดการร้านบอร์ดเกม - เวอร์ชัน 5
ฟีเจอร์: สร้างรายงานสรุปรายได้ เกมยอดนิยม แจ้งเตือนสต็อก และส่งออกเป็นไฟล์ report.txt
"""

import json
from datetime import datetime

DATA_FILE = "boardgame_data.json"
REPORT_FILE = "daily_report.txt"


def create_default_data():
    """สร้างโครงสร้างข้อมูลเริ่มต้น"""
    return {"rate_per_hour": 40.0, "games": [], "sessions": []}


def load_data(filename):
    """โหลดข้อมูลจากไฟล์ JSON"""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return create_default_data()


def save_data(filename, data):
    """บันทึกข้อมูลลงไฟล์ JSON"""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
        return True
    except OSError:
        return False


def read_non_empty_text(prompt):
    """รับข้อความที่ไม่เป็นค่าว่าง"""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("!! ห้ามเว้นว่าง")


def read_positive_int(prompt):
    """รับจำนวนเต็มบวก"""
    while True:
        try:
            val = int(input(prompt).strip())
            if val > 0:
                return val
            print("!! ต้องมากกว่า 0")
        except ValueError:
            print("!! กรุณากรอกตัวเลขจำนวนเต็ม")


def read_positive_float(prompt):
    """รับตัวเลขทศนิยมบวก"""
    while True:
        try:
            val = float(input(prompt).strip())
            if val > 0:
                return val
            print("!! ต้องมากกว่า 0")
        except ValueError:
            print("!! กรุณากรอกตัวเลข")


def find_game_by_id(games, game_id):
    """ค้นหาเกมตามรหัส"""
    for g in games:
        if g["id"].upper() == game_id.upper():
            return g
    return None


def add_board_game(data):
    """เพิ่มบอร์ดเกมใหม่"""
    game_id = f"BG{len(data['games']) + 1:03d}"
    name = read_non_empty_text("ชื่อบอร์ดเกม: ")
    category = read_non_empty_text("หมวดหมู่: ")
    qty = read_positive_int("จำนวนกล่อง: ")
    game = {"id": game_id, "name": name, "category": category, "total_qty": qty, "available_qty": qty}
    data["games"].append(game)
    save_data(DATA_FILE, data)
    print(f">> เพิ่มเกม {name} ({game_id}) สำเร็จ")
    return game


def list_board_games(data):
    """แสดงคลังบอร์ดเกมทั้งหมด"""
    print("\n--- คลังบอร์ดเกม ---")
    if not data["games"]:
        print("ไม่มีข้อมูลเกม")
        return 0
    print(f"{'ID':<7} {'Name':<22} {'Category':<14} {'Stock':<10} {'Status'}")
    print("-" * 68)
    for g in data["games"]:
        status = "พร้อมเล่น" if g["available_qty"] > 0 else "ถูกยืมหมด"
        stock = f"{g['available_qty']}/{g['total_qty']}"
        print(f"{g['id']:<7} {g['name']:<22} {g['category']:<14} {stock:<10} {status}")
    return len(data["games"])


def open_table_session(data):
    """เปิดโต๊ะและยืมบอร์ดเกม"""
    list_board_games(data)
    if not data["games"]:
        return None
    table_no = read_non_empty_text("หมายเลขโต๊ะ: ").upper()
    customer = read_non_empty_text("ชื่อลูกค้า: ")
    players = read_positive_int("จำนวนผู้เล่น: ")
    game_id = read_non_empty_text("รหัสเกมที่ยืม: ").upper()

    game = find_game_by_id(data["games"], game_id)
    if not game or game["available_qty"] <= 0:
        print("!! ไม่พบเกม หรือเกมถูกยืมหมดแล้ว")
        return None

    game["available_qty"] -= 1
    session = {
        "session_id": f"S{len(data['sessions']) + 1:03d}",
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
    print(f">> เปิดโต๊ะ {table_no} เรียบร้อย")
    return session


def checkout_session(data):
    """เช็กบิลและคืนเกม"""
    active = [s for s in data["sessions"] if s["status"] == "กำลังเล่น"]
    if not active:
        print("ไม่มีโต๊ะที่กำลังเล่น")
        return None
    for s in active:
        print(f"{s['session_id']} | โต๊ะ {s['table_no']} | {s['customer']} | เกม {s['game_name']}")

    sid = read_non_empty_text("รหัสที่ต้องการเช็กบิล: ").upper()
    target = next((s for s in active if s["session_id"] == sid), None)
    if not target:
        print("!! ไม่พบรหัสนี้")
        return None

    hours = read_positive_float("จำนวนชั่วโมงที่เล่น: ")
    cost = target["players"] * hours * data.get("rate_per_hour", 40.0)
    target["hours"] = hours
    target["total_cost"] = cost
    target["status"] = "เช็กบิลแล้ว"

    game = find_game_by_id(data["games"], target["game_id"])
    if game and game["available_qty"] < game["total_qty"]:
        game["available_qty"] += 1

    save_data(DATA_FILE, data)
    print(f">> ยอดชำระ {cost:,.2f} บาท คืนเกมเรียบร้อย")
    return target


def build_report_text(data):
    """ประมวลผลข้อมูลและสร้างข้อความรายงานสรุป"""
    lines = []
    lines.append("=" * 60)
    lines.append("รายงานสรุปผลการดำเนินงานร้านบอร์ดเกม (DAILY REPORT)")
    lines.append(f"วันที่ออกรายงาน: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    lines.append("=" * 60)

    total_revenue = 0.0
    total_players = 0
    completed_count = 0
    active_count = 0
    game_counts = {}

    for s in data["sessions"]:
        g_name = s["game_name"]
        game_counts[g_name] = game_counts.get(g_name, 0) + 1
        if s["status"] == "เช็กบิลแล้ว":
            total_revenue += s["total_cost"]
            total_players += s["players"]
            completed_count += 1
        else:
            active_count += 1

    lines.append(f"จำนวนโต๊ะที่เช็กบิลแล้ว : {completed_count} โต๊ะ")
    lines.append(f"จำนวนโต๊ะที่กำลังเล่น   : {active_count} โต๊ะ")
    lines.append(f"จำนวนลูกค้าที่ใช้บริการ : {total_players} คน")
    lines.append(f"รายได้รวมทั้งหมด       : {total_revenue:,.2f} บาท")
    lines.append("-" * 60)
    lines.append("อันดับความนิยมบอร์ดเกม:")
    if not game_counts:
        lines.append("  - ยังไม่มีประวัติการยืมเกม")
    else:
        sorted_games = sorted(game_counts.items(), key=lambda x: x[1], reverse=True)
        for idx, (g_name, count) in enumerate(sorted_games, start=1):
            lines.append(f"  {idx}. {g_name:<25} ถูกยืม {count} ครั้ง")

    lines.append("-" * 60)
    lines.append("สรุปสถานะคลังเกม (การตัดสินใจ):")
    for g in data["games"]:
        if g["available_qty"] == 0:
            note = "[แจ้งเตือน: ถูกยืมหมดทุกกล่อง]"
        else:
            note = f"[ว่าง {g['available_qty']}/{g['total_qty']} กล่อง]"
        lines.append(f"  - {g['id']} {g['name']:<22} {note}")
    lines.append("=" * 60)
    return "\n".join(lines)


def save_report_to_file(filename, report_text):
    """บันทึกรายงานสรุปลงไฟล์ข้อความ"""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(report_text)
        print(f">> บันทึกรายงานลงไฟล์ '{filename}' เรียบร้อยแล้ว")
        return True
    except OSError as err:
        print(f"!! ไม่สามารถบันทึกไฟล์รายงานได้: {err}")
        return False


def main():
    """ฟังก์ชันหลักเวอร์ชัน 5"""
    data = load_data(DATA_FILE)
    while True:
        print("\n=== ระบบจัดการร้านบอร์ดเกม (v5) ===")
        print("1) เพิ่มบอร์ดเกมใหม่")
        print("2) ดูคลังบอร์ดเกม")
        print("3) เปิดโต๊ะเล่นเกม / ยืมเกม")
        print("4) เช็กบิลและคืนเกม")
        print("5) แสดงและบันทึกรายงานสรุป (.txt)")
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
        elif choice == "5":
            report = build_report_text(data)
            print("\n" + report)
            save_report_to_file(REPORT_FILE, report)
        elif choice == "0":
            break
        else:
            print("!! เมนูไม่ถูกต้อง")
    return 0


if __name__ == "__main__":
    main()
