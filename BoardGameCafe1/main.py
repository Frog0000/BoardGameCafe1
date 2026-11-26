"""
โปรแกรมจัดการร้านบอร์ดเกม (Board Game Cafe Management System)
วิชา: PE104 โครงงานปลายภาค (เวอร์ชัน 6)
"""

import os
import sys

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(ROOT_DIR) == "version":
    sys.path.insert(0, os.path.dirname(ROOT_DIR))

from game_ops import (
    add_board_game,
    build_report_text,
    checkout_session,
    edit_or_delete_game,
    manage_settings_and_demo,
    open_table_session,
    view_all_sessions,
    view_and_search_games,
)
from storage import (
    DEFAULT_RATE,
    clear_screen,
    load_data,
    pause_screen,
    save_data,
    save_report_to_file,
)

DATA_FILE = "boardgame_data.json"
REPORT_FILE = "daily_report.txt"


def show_main_menu(rate, total_games, active_tables):
    """แสดงหน้าจอเมนูหลักและสถานะภาพรวมของร้านบอร์ดเกม"""
    print("=" * 56)
    print(f"   ระบบจัดการร้านบอร์ดเกม (เรท {rate:.0f} บาท/คน/ชม.)")
    print(f"   คลังเกม: {total_games} รายการ | โต๊ะที่กำลังเล่น: {active_tables} โต๊ะ")
    print("=" * 56)
    print("1) เพิ่มรายการบอร์ดเกมใหม่")
    print("2) ดูคลังบอร์ดเกมและการค้นหา")
    print("3) แก้ไขจำนวนกล่อง / ลบบอร์ดเกม")
    print("4) เปิดโต๊ะเล่นเกม / ยืมบอร์ดเกม")
    print("5) เช็กบิลและคืนบอร์ดเกม")
    print("6) ดูประวัติการเปิดโต๊ะทั้งหมด")
    print("7) สรุปรายงานประจำวันและบันทึกไฟล์ (.txt)")
    print("8) ตั้งค่าราคา / โหลดข้อมูลเกมตัวอย่าง")
    print("0) บันทึกและออกจากโปรแกรม")
    print("=" * 56)
    return True
def handle_menu_action(choice, data):
    """เรียกใช้ฟังก์ชันการทำงานตามหมายเลขเมนูที่ผู้ใช้เลือก"""
    if choice == "1":
        add_board_game(data, DATA_FILE)
    elif choice == "2":
        view_and_search_games(data)
    elif choice == "3":
        edit_or_delete_game(data, DATA_FILE)
    elif choice == "4":
        open_table_session(data, DATA_FILE)
    elif choice == "5":
        checkout_session(data, DATA_FILE)
    elif choice == "6":
        view_all_sessions(data)
    elif choice == "7":
        report_text = build_report_text(data)
        print("\n" + report_text)
        save_report_to_file(REPORT_FILE, report_text)
    elif choice == "8":
        manage_settings_and_demo(data, DATA_FILE)
    else:
        print("!! ไม่มีเมนูนี้ กรุณากรอกตัวเลข 0 ถึง 8 เท่านั้น")
    return True


def main():
    """ฟังก์ชันหลักสำหรับควบคุมการทำงานทั้งหมดของโปรแกรม"""
    data = load_data(DATA_FILE)
    input("กดปุ่ม Enter เพื่อเข้าสู่ระบบ...")

    while True:
        clear_screen()
        rate = data.get("rate_per_hour", DEFAULT_RATE)
        total_games = len(data["games"])
        active_tables = sum(1 for s in data["sessions"] if s["status"] == "กำลังเล่น")

        show_main_menu(rate, total_games, active_tables)
        choice = input("เลือกเมนูที่ต้องการ (0-8): ").strip()

        if choice == "0":
            save_data(DATA_FILE, data)
            clear_screen()
            print("บันทึกข้อมูลทั้งหมดเรียบร้อย ขอบคุณที่ใช้งานระบบร้านบอร์ดเกมครับ")
            break

        clear_screen()
        handle_menu_action(choice, data)
        pause_screen()

    return 0


if __name__ == "__main__":
    main()
