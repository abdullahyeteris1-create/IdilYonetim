import customtkinter as ctk
from database import get_students


class ScheduleWindow(ctk.CTkToplevel):

    def __init__(self, master):

        super().__init__(master)

        self.title("Haftalık Program")
        self.geometry("1000x700")

        title = ctk.CTkLabel(
            self,
            text="📅 Haftalık Ders Programı",
            font=("Arial", 24, "bold")
        )

        title.pack(pady=15)

        # Gün seçimi

        gunler = [
            "Pazartesi",
            "Salı",
            "Çarşamba",
            "Perşembe",
            "Cuma",
            "Cumartesi",
            "Pazar"
        ]

        self.gun = ctk.CTkComboBox(
            self,
            values=gunler,
            width=250
        )

        self.gun.set("Pazartesi")
        self.gun.pack(pady=15)

        # Ders alanı

        frame = ctk.CTkFrame(self)

        frame.pack(fill="both", expand=True, padx=20, pady=20)

        saatler = [
            "09:00",
            "10:30",
            "12:00",
            "14:00",
            "16:00",
            "17:30",
            "19:00",
            "20:30",
            "21:45"
        ]

        students = [""]
        students.extend([row[1] for row in get_students()])

        self.combos = []

        for i, saat in enumerate(saatler):

            lbl = ctk.CTkLabel(
                frame,
                text=saat,
                width=80
            )

            lbl.grid(row=i, column=0, padx=10, pady=8)

            combo = ctk.CTkComboBox(
                frame,
                values=students,
                width=350
            )

            combo.grid(row=i, column=1, padx=10)

            self.combos.append(combo)

        save = ctk.CTkButton(
            self,
            text="💾 Programı Kaydet",
            state="disabled"
        )

        save.pack(pady=20)