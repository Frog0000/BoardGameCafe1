"""
โมดูลจัดการการทำงานของร้านบอร์ดเกม:
คลังเกม การค้นหา การเปิดโต๊ะ การเช็กบิล และการสร้างรายงานสรุป
"""

from datetime import datetime
from storage import (
    DEFAULT_RATE,
    read_non_empty_text,
    read_positive_float,
    read_positive_int,
    save_data,
)


def generate_next_id(items, key_name, prefix):
    """สร้างรหัสอัตโนมัติถัดไป เช่น BG001, BG002 เพื่อป้องกันรหัสซ้ำเมื่อมีการลบข้อมูล"""
    max_num = 0
    for item in items:
        code = item.get(key_name, "")
        if code.startswith(prefix):
            num_part = code[len(prefix):]
            if num_part.isdigit():
                num_val = int(num_part)
                if num_val > max_num:
                    max_num = num_val
    return f"{prefix}{max_num + 1:03d}"


def find_game_by_id(games, game_id):
    """ค้นหาบอร์ดเกมจากรหัสเกม คืนค่าเป็น dict ของเกมนั้น หรือ None หากไม่พบ"""
    target_id = game_id.strip().upper()
    for game in games:
        if game["id"].upper() == target_id:
            return game
    return None


def add_board_game(data, data_file):
    """เพิ่มรายการบอร์ดเกมใหม่เข้าสู่คลังของร้าน"""
    print("\n--- เพิ่มรายการบอร์ดเกมใหม่ ---")
    name = read_non_empty_text("ชื่อบอร์ดเกม: ")
    for existing in data["games"]:
        if existing["name"].lower() == name.lower():
            print(f"!! มีเกมชื่อ '{existing['name']}' อยู่ในระบบแล้ว (รหัส {existing['id']})")
            return None

    category = read_non_empty_text("หมวดหมู่ (เช่น Party, Strategy, Family): ")
    min_players = read_positive_int("จำนวนผู้เล่นขั้นต่ำ (คน): ")
    max_players = read_positive_int("จำนวนผู้เล่นสูงสุด (คน): ")
    if max_players < min_players:
        print("!! จำนวนผู้เล่นสูงสุดน้อยกว่าขั้นต่ำ ระบบปรับให้เท่ากับขั้นต่ำอัตโนมัติ")
        max_players = min_players

    qty = read_positive_int("จำนวนกล่องทั้งหมดที่มีในร้าน: ")
    game_id = generate_next_id(data["games"], "id", "BG")

    new_game = {
        "id": game_id,
        "name": name,
        "category": category,
        "min_players": min_players,
        "max_players": max_players,
        "total_qty": qty,
        "available_qty": qty
    }
    data["games"].append(new_game)
    save_data(data_file, data)
    print(f">> เพิ่มบอร์ดเกม '{name}' (รหัส {game_id}) จำนวน {qty} กล่องสำเร็จ")
    return new_game
def display_game_table(games):
    """แสดงตารางรายการบอร์ดเกมที่ส่งเข้ามา"""
    if len(games) == 0:
        print("ไม่พบรายการบอร์ดเกม")
        return 0

    print("-" * 82)
    print(f"{'ID':<7} {'Game Name':<24} {'Category':<14} {'Players':<10} {'Stock':<9} {'Status'}")
    print("-" * 82)
    for g in games:
        players_str = f"{g.get('min_players', 2)}-{g.get('max_players', 4)}"
        stock_str = f"{g['available_qty']}/{g['total_qty']}"
        status_str = "Available" if g["available_qty"] > 0 else "Out of Stock"
        print(f"{g['id']:<7} {g['name']:<24} {g['category']:<14} {players_str:<10} {stock_str:<9} {status_str}")
    print("-" * 82)
    return len(games)


def view_and_search_games(data):
    """ดูคลังบอร์ดเกมทั้งหมด หรือค้นหาตามชื่อ/หมวดหมู่/จำนวนผู้เล่น"""
    print("\n--- คลังบอร์ดเกมและการค้นหา ---")
    if len(data["games"]) == 0:
        print("ยังไม่มีข้อมูลบอร์ดเกมในระบบ กรุณาเพิ่มเกมก่อน")
        return 0

    print("1) แสดงบอร์ดเกมทั้งหมด")
    print("2) ค้นหาตามชื่อเกมหรือหมวดหมู่")
    print("3) ค้นหาเกมที่รองรับจำนวนผู้เล่นที่ต้องการ")
    sub_choice = input("เลือกวิธีดูข้อมูล (1-3): ").strip()

    if sub_choice == "1":
        return display_game_table(data["games"])
    elif sub_choice == "2":
        keyword = read_non_empty_text("พิมพ์คำค้นหา (ชื่อเกม หรือ หมวดหมู่): ").lower()
        matched = [
            g for g in data["games"]
            if keyword in g["name"].lower() or keyword in g["category"].lower()
        ]
        print(f"ผลการค้นหาคำว่า '{keyword}': พบ {len(matched)} รายการ")
        return display_game_table(matched)
    elif sub_choice == "3":
        num_p = read_positive_int("ระบุจำนวนผู้เล่น (คน): ")
        matched = [
            g for g in data["games"]
            if g.get("min_players", 1) <= num_p <= g.get("max_players", 99)
        ]
        print(f"เกมที่เหมาะสำหรับผู้เล่น {num_p} คน: พบ {len(matched)} รายการ")
        return display_game_table(matched)
    else:
        print("!! ตัวเลือกไม่ถูกต้อง แสดงรายการทั้งหมดแทน")
        return display_game_table(data["games"])


def edit_or_delete_game(data, data_file):
    """แก้ไขจำนวนกล่องของบอร์ดเกม หรือลบบอร์ดเกมออกจากระบบ"""
    print("\n--- แก้ไขจำนวนกล่อง / ลบบอร์ดเกม ---")
    if not data["games"]:
        print("ยังไม่มีข้อมูลบอร์ดเกมในระบบ")
        return False

    display_game_table(data["games"])
    game_id = read_non_empty_text("ระบุรหัสเกมที่ต้องการจัดการ (เช่น BG001): ").upper()
    game = find_game_by_id(data["games"], game_id)

    if game is None:
        print(f"!! ไม่พบรหัสเกม '{game_id}'")
        return False

    print(f"เลือกจัดการเกม: {game['name']} (ว่าง {game['available_qty']}/{game['total_qty']} กล่อง)")
    print("1) เพิ่มจำนวนกล่องในคลัง (ซื้อเกมเพิ่ม)")
    print("2) ลบบอร์ดเกมนี้ออกจากระบบ")
    action = input("เลือกคำสั่ง (1-2): ").strip()

    if action == "1":
        add_qty = read_positive_int("จำนวนกล่องที่ต้องการเพิ่ม: ")
        game["total_qty"] += add_qty
        game["available_qty"] += add_qty
        save_data(data_file, data)
        print(f">> อัปเดตสต็อก '{game['name']}' เป็น {game['available_qty']}/{game['total_qty']} กล่องเรียบร้อย")
        return True
    elif action == "2":
        borrowed = game["total_qty"] - game["available_qty"]
        if borrowed > 0:
            print(f"!! ไม่สามารถลบได้ เนื่องจากมีลูกค้ากำลังยืมเกมนี้อยู่ {borrowed} กล่อง")
            return False
        confirm = input(f"ยืนยันการลบ '{game['name']}'? (พิมพ์ Y เพื่อยืนยัน): ").strip().upper()
        if confirm == "Y":
            data["games"].remove(game)
            save_data(data_file, data)
            print(f">> ลบเกม '{game['name']}' ออกจากระบบแล้ว")
            return True
        print("ยกเลิกการลบข้อมูล")
        return False
    else:
        print("!! ยกเลิกคำสั่ง เนื่องจากเลือกเมนูไม่ถูกต้อง")
        return False
def open_table_session(data, data_file):
    """เปิดโต๊ะให้ลูกค้าเข้าเล่นและบันทึกการยืมบอร์ดเกม"""
    print("\n--- เปิดโต๊ะเล่นเกม / ยืมบอร์ดเกม ---")
    available_games = [g for g in data["games"] if g["available_qty"] > 0]
    if len(available_games) == 0:
        print("!! ไม่มีบอร์ดเกมที่พร้อมให้ยืมในขณะนี้")
        return None

    display_game_table(available_games)
    table_no = read_non_empty_text("หมายเลขโต๊ะ (เช่น T01, T02): ").upper()
    for s in data["sessions"]:
        if s["table_no"] == table_no and s["status"] == "กำลังเล่น":
            print(f"!! โต๊ะ {table_no} กำลังเปิดใช้งานอยู่ (รหัส {s['session_id']}) กรุณาเลือกโต๊ะอื่น")
            return None

    customer_name = read_non_empty_text("ชื่อลูกค้าผู้จองโต๊ะ: ")
    players = read_positive_int("จำนวนผู้เล่น (คน): ")
    game_id = read_non_empty_text("เลือกรหัสเกมที่ต้องการยืม (เช่น BG001): ").upper()

    game = find_game_by_id(data["games"], game_id)
    if game is None:
        print("!! ไม่พบรหัสเกมนี้ในระบบ")
        return None
    if game["available_qty"] <= 0:
        print(f"!! เกม '{game['name']}' ถูกยืมหมดแล้ว")
        return None

    if players < game.get("min_players", 1) or players > game.get("max_players", 99):
        print(f"หมายเหตุ: เกมนี้แนะนำผู้เล่น {game.get('min_players')}-{game.get('max_players')} คน")

    game["available_qty"] -= 1
    session_id = generate_next_id(data["sessions"], "session_id", "S")
    new_session = {
        "session_id": session_id,
        "table_no": table_no,
        "customer": customer_name,
        "players": players,
        "game_id": game["id"],
        "game_name": game["name"],
        "hours": 0.0,
        "total_cost": 0.0,
        "status": "กำลังเล่น",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    data["sessions"].append(new_session)
    save_data(data_file, data)
    print(f">> เปิดโต๊ะ {table_no} สำเร็จ | รหัส: {session_id} | เกม: {game['name']}")
    return new_session


def calculate_session_fee(players, hours, rate_per_hour):
    """คำนวณค่าบริการเล่นบอร์ดเกมจากจำนวนผู้เล่น ชั่วโมง และอัตราค่าบริการ"""
    total = float(players) * float(hours) * float(rate_per_hour)
    return round(total, 2)


def checkout_session(data, data_file):
    """เช็กบิลคิดเงินโต๊ะที่เล่นเสร็จแล้ว และคืนสต็อกบอร์ดเกม"""
    print("\n--- เช็กบิลและคืนบอร์ดเกม ---")
    active_sessions = [s for s in data["sessions"] if s["status"] == "กำลังเล่น"]
    if len(active_sessions) == 0:
        print("ไม่มีโต๊ะที่กำลังเล่นอยู่ในขณะนี้")
        return None

    print("-" * 75)
    print(f"{'ID':<6} {'Table':<7} {'Customer':<18} {'Players':<9} {'Game Name'}")
    print("-" * 75)
    for s in active_sessions:
        print(f"{s['session_id']:<6} {s['table_no']:<7} {s['customer']:<18} {s['players']:<9} {s['game_name']}")
    print("-" * 75)

    sid = read_non_empty_text("กรอกรหัสการเล่นที่ต้องการเช็กบิล (เช่น S001): ").upper()
    target = None
    for s in active_sessions:
        if s["session_id"].upper() == sid:
            target = s
            break

    if target is None:
        print(f"!! ไม่พบรหัส '{sid}' ในรายการโต๊ะที่กำลังเล่น")
        return None

    hours = read_positive_float("กรอกจำนวนชั่วโมงที่เล่น (เช่น 1.5, 2, 3): ")
    rate = data.get("rate_per_hour", DEFAULT_RATE)
    total_cost = calculate_session_fee(target["players"], hours, rate)

    target["hours"] = hours
    target["total_cost"] = total_cost
    target["status"] = "เช็กบิลแล้ว"

    game = find_game_by_id(data["games"], target["game_id"])
    if game is not None and game["available_qty"] < game["total_qty"]:
        game["available_qty"] += 1

    save_data(data_file, data)
    print("\n" + "*" * 45)
    print(f"ใบเสร็จรับเงินรหัส: {target['session_id']} (โต๊ะ {target['table_no']})")
    print(f"ลูกค้า: {target['customer']} | เกม: {target['game_name']}")
    print(f"คำนวณ: {target['players']} คน x {hours} ชม. x {rate:.2f} บาท")
    print(f"ยอดชำระสุทธิ: {total_cost:,.2f} บาท")
    print("*" * 45)
    return target
def view_all_sessions(data):
    """แสดงประวัติการเปิดโต๊ะทั้งหมดทั้งที่กำลังเล่นและเช็กบิลแล้ว"""
    print("\n--- ประวัติการเปิดโต๊ะทั้งหมด ---")
    sessions = data["sessions"]
    if len(sessions) == 0:
        print("ยังไม่มีประวัติการเปิดโต๊ะในระบบ")
        return 0

    print("-" * 88)
    print(f"{'ID':<6} {'Table':<7} {'Customer':<15} {'Game':<18} {'Hrs':<6} {'Cost(THB)':<11} {'Status'}")
    print("-" * 88)
    for s in sessions:
        hrs_str = f"{s['hours']:.1f}" if s["hours"] > 0 else "-"
        cost_str = f"{s['total_cost']:,.2f}" if s["total_cost"] > 0 else "-"
        print(f"{s['session_id']:<6} {s['table_no']:<7} {s['customer']:<15} {s['game_name']:<18} {hrs_str:<6} {cost_str:<11} {s['status']}")
    print("-" * 88)
    return len(sessions)


def build_report_text(data):
    """วิเคราะห์ข้อมูลทั้งหมดและสร้างข้อความรายงานสรุปประจำวัน"""
    now_str = datetime.now().strftime("%d-%m-%Y %H:%M")
    rate = data.get("rate_per_hour", DEFAULT_RATE)

    total_revenue = 0.0
    total_hours = 0.0
    total_players = 0
    completed_tables = 0
    active_tables = 0
    game_usage = {}

    for s in data["sessions"]:
        g_name = s["game_name"]
        game_usage[g_name] = game_usage.get(g_name, 0) + 1
        if s["status"] == "เช็กบิลแล้ว":
            completed_tables += 1
            total_revenue += s["total_cost"]
            total_hours += s["hours"]
            total_players += s["players"]
        else:
            active_tables += 1

    lines = []
    lines.append("=" * 66)
    lines.append("รายงานสรุปผลการดำเนินงานร้านบอร์ดเกม (BOARD GAME CAFE REPORT)")
    lines.append(f"เวลาออกรายงาน: {now_str} | อัตราค่าบริการ: {rate:.2f} บาท/คน/ชม.")
    lines.append("=" * 66)
    lines.append(f"1. โต๊ะที่เช็กบิลแล้ว      : {completed_tables} โต๊ะ")
    lines.append(f"2. โต๊ะที่กำลังเล่นอยู่     : {active_tables} โต๊ะ")
    lines.append(f"3. จำนวนลูกค้าสะสม      : {total_players} คน")
    lines.append(f"4. ชั่วโมงให้บริการรวม   : {total_hours:.1f} ชั่วโมง")
    lines.append(f"5. รายได้รวมทั้งหมด      : {total_revenue:,.2f} บาท")
    lines.append("-" * 66)
    lines.append("อันดับบอร์ดเกมยอดนิยม (เรียงตามจำนวนครั้งที่ถูกยืม):")

    if len(game_usage) == 0:
        lines.append("   - ยังไม่มีประวัติการยืมบอร์ดเกม")
    else:
        ranked = sorted(game_usage.items(), key=lambda x: x, reverse=True)
        for rank, (name, count) in enumerate(ranked, start=1):
            lines.append(f"   อันดับ {rank}: {name:<25} ถูกยืม {count} ครั้ง")

    lines.append("-" * 66)
    lines.append("สถานะคลังบอร์ดเกมและการแจ้งเตือน:")
    if len(data["games"]) == 0:
        lines.append("   - ไม่มีข้อมูลบอร์ดเกมในคลัง")
    else:
        for g in data["games"]:
            if g["available_qty"] == 0:
                alert = ">> [แจ้งเตือน: ถูกยืมหมดทุกกล่อง]"
            elif g["available_qty"] == 1:
                alert = ">> [เหลือ 1 กล่องสุดท้าย]"
            else:
                alert = f">> [พร้อมให้บริการ {g['available_qty']}/{g['total_qty']} กล่อง]"
            lines.append(f"   {g['id']} {g['name']:<24} {alert}")

    lines.append("=" * 66)
    return "\n".join(lines)


def manage_settings_and_demo(data, data_file):
    """ตั้งค่าอัตราค่าบริการรายชั่วโมง หรือโหลดข้อมูลจำลองสำหรับทดสอบ"""
    print("\n--- ตั้งค่าร้าน / โหลดข้อมูลจำลอง ---")
    print(f"อัตราค่าบริการปัจจุบัน: {data.get('rate_per_hour', DEFAULT_RATE):.2f} บาท/คน/ชั่วโมง")
    print("1) เปลี่ยนอัตราค่าบริการรายชั่วโมง")
    print("2) โหลดข้อมูลบอร์ดเกมตัวอย่าง (5 เกม) สำหรับทดสอบ")
    sub = input("เลือกคำสั่ง (1-2): ").strip()

    if sub == "1":
        new_rate = read_positive_float("กรอกอัตราค่าบริการใหม่ (บาท/คน/ชม.): ")
        data["rate_per_hour"] = new_rate
        save_data(data_file, data)
        print(f">> เปลี่ยนอัตราค่าบริการเป็น {new_rate:.2f} บาท/คน/ชม. เรียบร้อย")
        return True
    elif sub == "2":
        sample_games = [
            {"id": "BG001", "name": "Catan", "category": "Strategy", "min_players": 3, "max_players": 4, "total_qty": 2, "available_qty": 2},
            {"id": "BG002", "name": "Splendor", "category": "Family", "min_players": 2, "max_players": 4, "total_qty": 3, "available_qty": 3},
            {"id": "BG003", "name": "Avalon", "category": "Party", "min_players": 5, "max_players": 10, "total_qty": 2, "available_qty": 2},
            {"id": "BG004", "name": "Dixit", "category": "Party", "min_players": 3, "max_players": 6, "total_qty": 1, "available_qty": 1},
            {"id": "BG005", "name": "Ticket to Ride", "category": "Family", "min_players": 2, "max_players": 5, "total_qty": 2, "available_qty": 2}
        ]
        added = 0
        existing_names = {g["name"].lower() for g in data["games"]}
        for sg in sample_games:
            if sg["name"].lower() not in existing_names:
                sg["id"] = generate_next_id(data["games"], "id", "BG")
                data["games"].append(sg)
                added += 1
        save_data(data_file, data)
        print(f">> เพิ่มข้อมูลบอร์ดเกมตัวอย่างสำเร็จ {added} รายการ")
        return True
    else:
        print("!! ยกเลิกคำสั่ง")
        return False
