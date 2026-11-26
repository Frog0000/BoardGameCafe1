"""
โมดูลจัดการไฟล์ข้อมูล การรับค่าจากผู้ใช้ และการควบคุมหน้าจอเทอร์มินัล
"""

import json
import os

DEFAULT_RATE = 40.0


def clear_screen():
    """ล้างหน้าจอเทอร์มินัลให้สะอาดรองรับทั้ง Windows และ Mac/Linux"""
    os.system("cls" if os.name == "nt" else "clear")
    return True


def pause_screen():
    """หยุดรอให้ผู้ใช้กด Enter ก่อนล้างหน้าจอกลับสู่เมนูหลัก"""
    input("\nกดปุ่ม Enter เพื่อกลับสู่เมนูหลัก...")
    return True


def create_default_data():
    """สร้างและคืนค่าโครงสร้างข้อมูลเริ่มต้นของร้านบอร์ดเกม"""
    default_structure = {
        "shop_name": "Board Game Cafe",
        "rate_per_hour": DEFAULT_RATE,
        "games": [],
        "sessions": []
    }
    return default_structure


def load_data(filename):
    """อ่านข้อมูลจากไฟล์ JSON และตรวจสอบความสมบูรณ์ของโครงสร้างข้อมูล"""
    if not os.path.exists(filename):
        print(f">> ไม่พบไฟล์ '{filename}' ระบบเริ่มต้นด้วยฐานข้อมูลว่าง")
        return create_default_data()

    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
            if not isinstance(data, dict):
                return create_default_data()
            if "games" not in data or "sessions" not in data:
                return create_default_data()
            if "rate_per_hour" not in data:
                data["rate_per_hour"] = DEFAULT_RATE
            return data
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        print("!! ไฟล์ข้อมูลมีปัญหา ระบบเริ่มต้นใหม่ด้วยข้อมูลว่าง")
        return create_default_data()
def save_data(filename, data):
    """บันทึกข้อมูลทั้งหมดในพจนานุกรม data ลงไฟล์ JSON"""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
        return True
    except OSError as err:
        print(f"!! ไม่สามารถบันทึกไฟล์ข้อมูลได้: {err}")
        return False


def save_report_to_file(filename, report_text):
    """บันทึกรายงานสรุปลงไฟล์ข้อความ (.txt)"""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(report_text)
        print(f">> บันทึกรายงานสรุปลงไฟล์ '{filename}' เรียบร้อยแล้ว")
        return True
    except OSError as err:
        print(f"!! เกิดข้อผิดพลาดในการบันทึกไฟล์รายงาน: {err}")
        return False


def read_non_empty_text(prompt):
    """รับข้อความจากผู้ใช้และตรวจสอบว่าต้องไม่เป็นค่าว่าง"""
    while True:
        text = input(prompt).strip()
        if text == "":
            print("!! ข้อมูลห้ามเว้นว่าง กรุณากรอกใหม่อีกครั้ง")
            continue
        return text


def read_positive_int(prompt):
    """รับค่าตัวเลขจำนวนเต็มที่มากกว่า 0 โดยป้องกันการกรอกตัวอักษร"""
    while True:
        raw_text = input(prompt).strip()
        try:
            value = int(raw_text)
        except ValueError:
            print("!! กรุณากรอกเป็นตัวเลขจำนวนเต็มเท่านั้น")
            continue
        if value <= 0:
            print("!! ค่าตัวเลขต้องมากกว่า 0")
            continue
        return value


def read_positive_float(prompt):
    """รับค่าตัวเลขทศนิยมที่มากกว่า 0 โดยป้องกันการกรอกตัวอักษร"""
    while True:
        raw_text = input(prompt).strip()
        try:
            value = float(raw_text)
        except ValueError:
            print("!! กรุณากรอกเป็นตัวเลขเท่านั้น (เช่น 1.5 หรือ 2)")
            continue
        if value <= 0:
            print("!! ค่าตัวเลขต้องมากกว่า 0")
            continue
        return value
