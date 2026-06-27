import customtkinter as ctk
from database import add_student, get_students


class StudentWindow(ctk.CTkToplevel):

    def __init__(self, master):
        super().__init__(master)

        self.title("Öğrenci Yönetimi")
        self.geometry("900x650")

        title = ctk.CTkLabel(
            self,
            text="👨‍🎓 Öğrenci Yönetimi",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=15)

        form = ctk.CTkFrame(self)
        form.pack(fill="x", padx=20)

        # Ad Soyad
        ctk.CTkLabel(form, text="Ad Soyad").grid(row=0, column=0, sticky="w", pady=5)

        self.adsoyad = ctk.CTkEntry(form, width=300)
        self.adsoyad.grid(row=0, column=1)

        # Sınıf
        ctk.CTkLabel(form, text="Sınıf").grid(row=1, column=0, sticky="w", pady=5)

        self.sinif = ctk.CTkEntry(form, width=300)
        self.sinif.grid(row=1, column=1)

        # Veli
        ctk.CTkLabel(form, text="Veli").grid(row=2, column=0, sticky="w", pady=5)

        self.veli = ctk.CTkEntry(form, width=300)
        self.veli.grid(row=2, column=1)

        # Telefon
        ctk.CTkLabel(form, text="Telefon").grid(row=3, column=0, sticky="w", pady=5)

        self.telefon = ctk.CTkEntry(form, width=300)
        self.telefon.grid(row=3, column=1)

        # Başlangıç
        ctk.CTkLabel(form, text="Başlangıç").grid(row=4, column=0, sticky="w", pady=5)

        self.baslangic = ctk.CTkEntry(form, width=300)
        self.baslangic.grid(row=4, column=1)

        # Notlar
        ctk.CTkLabel(form, text="Notlar").grid(row=5, column=0, sticky="nw", pady=5)

        self.notlar = ctk.CTkTextbox(form, width=300, height=80)
        self.notlar.grid(row=5, column=1)

        # Kaydet Butonu
        save = ctk.CTkButton(
            self,
            text="💾 Kaydet",
            command=self.kaydet
        )

        save.pack(pady=15)

        # Öğrenci Listesi
        ctk.CTkLabel(
            self,
            text="Kayıtlı Öğrenciler",
            font=("Arial", 18, "bold")
        ).pack()

        self.liste = ctk.CTkTextbox(self, width=500, height=180)
        self.liste.pack(pady=10)

        self.listeyi_yenile()

    def listeyi_yenile(self):

        self.liste.delete("1.0", "end")

        for row in get_students():
            self.liste.insert("end", f"{row[1]}\n")

    def kaydet(self):

        add_student(
            self.adsoyad.get(),
            self.sinif.get(),
            self.veli.get(),
            self.telefon.get(),
            self.baslangic.get(),
            self.notlar.get("1.0", "end")
        )

        self.adsoyad.delete(0, "end")
        self.sinif.delete(0, "end")
        self.veli.delete(0, "end")
        self.telefon.delete(0, "end")
        self.baslangic.delete(0, "end")
        self.notlar.delete("1.0", "end")

        self.listeyi_yenile()