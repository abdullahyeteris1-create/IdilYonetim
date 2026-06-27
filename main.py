from views.schedule_page import ScheduleWindow
import customtkinter as ctk
from database import create_database
from views.student_page import StudentWindow
# Tema ayarları
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# Ana pencere
app = ctk.CTk()

def open_students():
    StudentWindow(app)

def open_schedule():
    ScheduleWindow(app)

app.title("İdil Hızlı Okuma Yönetim Sistemi")
app.geometry("1200x700")


# Sol Menü
menu = ctk.CTkFrame(app, width=220)
menu.pack(side="left", fill="y")

logo = ctk.CTkLabel(
    menu,
    text="İDİL\nHIZLI OKUMA",
    font=("Arial", 22, "bold")
)
logo.pack(pady=25)

menu_items = [
    "🏠 Dashboard",
    "👨‍🎓 Öğrenciler",
    "📅 Haftalık Program",
    "📖 Ders Kayıtları",
    "📈 Gelişim Raporu",
    "👨‍👩‍👧 Veli Raporu",
    "⚙ Ayarlar"
]
for item in menu_items:

    if item == "👨‍🎓 Öğrenciler":

        btn = ctk.CTkButton(
            menu,
            text=item,
            command=open_students
        )

    elif item == "📅 Haftalık Program":

        btn = ctk.CTkButton(
            menu,
            text=item,
            command=open_schedule
        )

    else:

        btn = ctk.CTkButton(
            menu,
            text=item
        )

    btn.pack(pady=5, padx=10, fill="x")


# Sağ Alan
content = ctk.CTkFrame(app)
content.pack(side="right", expand=True, fill="both")

title = ctk.CTkLabel(
    content,
    text="İdil Hızlı Okuma Yönetim Sistemi",
    font=("Arial", 28, "bold")
)
title.pack(pady=70)

subtitle = ctk.CTkLabel(
    content,
    text="v0.1 - İlk Çalışan Sürüm",
    font=("Arial", 18)
)
subtitle.pack()
create_database()
app.mainloop()