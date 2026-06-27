import sqlite3
from pathlib import Path

# Proje klasörü
BASE_DIR = Path(__file__).resolve().parent

# database klasörü
DB_DIR = BASE_DIR / "database"
DB_DIR.mkdir(exist_ok=True)

# Veritabanı dosyası
DB_FILE = DB_DIR / "idil.db"


def get_connection():
    return sqlite3.connect(DB_FILE)


def create_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            adsoyad TEXT NOT NULL,
            sinif TEXT,
            veli TEXT,
            telefon TEXT,
            baslangic TEXT,
            notlar TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_student(adsoyad, sinif, veli, telefon, baslangic, notlar):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students
        (adsoyad, sinif, veli, telefon, baslangic, notlar)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        adsoyad,
        sinif,
        veli,
        telefon,
        baslangic,
        notlar
    ))

    conn.commit()
    conn.close()


def get_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, adsoyad
        FROM students
        ORDER BY adsoyad
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows