import customtkinter as ctk
import hashlib
from tkinter import messagebox
from PIL import Image
import os
from database import Database
from session import Session

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

class AtkGoApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("AtkGo - Smart System")
        self.geometry("450x800")
        self.db = Database()
        self.session = Session()
        self.show_login_page()

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def clear_screen(self):
        for widget in self.winfo_children():
            widget.destroy()

    def show_login_page(self):
        self.clear_screen()
        self.configure(fg_color="#5B73C9")
        
        logo_path = os.path.join("assets", "Logoapk.png")
        try:
            img = Image.open(logo_path)
            my_image = ctk.CTkImage(light_image=img, dark_image=img, size=(130, 130))
            ctk.CTkLabel(self, image=my_image, text="").pack(pady=(40, 10))
        except:
            ctk.CTkLabel(self, text="AtkGo", font=("Arial Bold", 30), text_color="white").pack(pady=50)

        card = ctk.CTkFrame(self, fg_color="white", corner_radius=25)
        card.pack(padx=30, pady=10, fill="both", expand=True)

        self.role_var = ctk.StringVar(value="Konsumen")
        ctk.CTkSegmentedButton(card, values=["KONSUMEN", "PRODUSEN"], variable=self.role_var).pack(pady=20, padx=20, fill="x")

        self.email_entry = ctk.CTkEntry(card, placeholder_text="Email", height=45)
        self.email_entry.pack(pady=10, padx=20, fill="x")
        self.pw_entry = ctk.CTkEntry(card, placeholder_text="Password", show="*", height=45)
        self.pw_entry.pack(pady=10, padx=20, fill="x")

        ctk.CTkButton(card, text="MASUK", command=self.handle_login, fg_color="#5B73C9", height=45).pack(pady=20, padx=20, fill="x")
        
        lbl = ctk.CTkLabel(card, text="Daftar Akun Baru", text_color="#5B73C9", cursor="hand2")
        lbl.pack(pady=5)
        lbl.bind("<Button-1>", lambda e: self.show_register_page())

    def handle_login(self):
        email, pw, role = self.email_entry.get(), self.pw_entry.get(), self.role_var.get()
        user = self.db.check_user(email)
        
        if user and user["password"] == self.hash_password(pw):
            if user["role"].upper() == role.upper():
                self.session.set_user(user)
                self.show_dashboard(user)
            else:
                messagebox.showerror("Akses Ditolak", f"Akun ini terdaftar sebagai {user['role']}, bukan {role}!")
        else:
            messagebox.showerror("Error", "Email atau Password salah!")

    def show_register_page(self):
        self.clear_screen()
        ctk.CTkLabel(self, text="Registrasi User", font=("Arial Bold", 20), text_color="white").pack(pady=30)
        card = ctk.CTkFrame(self, fg_color="white", corner_radius=25)
        card.pack(padx=30, pady=10, fill="both", expand=True)
        
        reg_email = ctk.CTkEntry(card, placeholder_text="Email")
        reg_email.pack(pady=10, padx=20, fill="x")
        reg_nama = ctk.CTkEntry(card, placeholder_text="Nama Lengkap")
        reg_nama.pack(pady=10, padx=20, fill="x")
        reg_pw = ctk.CTkEntry(card, placeholder_text="Password", show="*")
        reg_pw.pack(pady=10, padx=20, fill="x")
        
        def do_reg():
            if not reg_email.get() or not reg_nama.get() or not reg_pw.get(): return
            self.db.save_user(reg_email.get(), {
                "nama": reg_nama.get(), 
                "password": self.hash_password(reg_pw.get()), 
                "role": self.role_var.get()
            })
            messagebox.showinfo("Sukses", "Akun berhasil dibuat!")
            self.show_login_page()

        ctk.CTkButton(card, text="DAFTAR SEKARANG", command=do_reg, fg_color="#5B73C9").pack(pady=20, padx=20, fill="x")
        btn = ctk.CTkLabel(card, text="Kembali", text_color="gray", cursor="hand2")
        btn.pack()
        btn.bind("<Button-1>", lambda e: self.show_login_page())

    def show_dashboard(self, user):
        self.clear_screen()
        self.configure(fg_color="#F2F2F2")
        
        if user['role'].lower() == "konsumen":
            self.draw_consumer_ui(user)
        else:
            self.draw_producer_ui(user)

    def draw_consumer_ui(self, user):
        header = ctk.CTkFrame(self, fg_color="#5B73C9", corner_radius=0, height=100)
        header.pack(fill="x")
        ctk.CTkLabel(header, text=f"👤 {user['nama']}", font=("Arial Bold", 18), text_color="white").pack(side="left", padx=20, pady=25)
        ctk.CTkButton(header, text="Keluar", width=60, fg_color="#FF4747", command=self.show_login_page).pack(side="right", padx=20)

        search_bar = ctk.CTkEntry(self, placeholder_text="🔍 Cari toko terdekat...", height=40, corner_radius=20)
        search_bar.pack(fill="x", padx=20, pady=15)

        ctk.CTkLabel(self, text="Daftar Toko & Antrean", font=("Arial Bold", 14), text_color="black").pack(anchor="w", padx=25)
        
        stores = [("Mitra Print", "🟢 Sepi", "100m"), ("Gadjah ATK", "🟡 Sedang", "400m"), ("Flash Print", "🔴 Padat", "900m")]
        for name, status, dist in stores:
            color = "#2ECC71" if "🟢" in status else "#F1C40F" if "🟡" in status else "#E74C3C"
            f = ctk.CTkFrame(self, fg_color="white", corner_radius=15)
            f.pack(fill="x", padx=20, pady=5)
            ctk.CTkLabel(f, text=f"{name} ({dist})", font=("Arial Bold", 13)).pack(side="left", padx=15, pady=15)
            btn = ctk.CTkButton(f, text=status, width=80, fg_color=color, command=self.open_print_form)
            btn.pack(side="right", padx=10)

        ctk.CTkLabel(self, text="Katalog ATK", font=("Arial Bold", 14), text_color="black").pack(anchor="w", padx=25, pady=(15, 0))
        scroll = ctk.CTkScrollableFrame(self, orientation="horizontal", height=100, fg_color="transparent")
        scroll.pack(fill="x", padx=15)
        for item in ["Pulpen", "Kertas A4", "Map", "Buku"]:
            card = ctk.CTkFrame(scroll, fg_color="white", width=80, height=80)
            card.pack(side="left", padx=5)
            ctk.CTkLabel(card, text=item, font=("Arial", 11)).place(relx=0.5, rely=0.5, anchor="center")

    def open_print_form(self):
        form = ctk.CTkToplevel(self)
        form.title("Konfigurasi Cetak")
        form.geometry("350x450")
        ctk.CTkLabel(form, text="Detail Pesanan Print", font=("Arial Bold", 16)).pack(pady=20)
        ctk.CTkOptionMenu(form, values=["Warna", "Hitam Putih"]).pack(pady=10)
        ctk.CTkOptionMenu(form, values=["A4", "F4", "A3"]).pack(pady=10)
        ctk.CTkEntry(form, placeholder_text="Jumlah Lembar").pack(pady=10)
        ctk.CTkButton(form, text="Kirim & Bayar (Escrow)", fg_color="#2ECC71", 
                       command=lambda: messagebox.showinfo("Escrow Active", "Kode Ambil: PS-729\nDana ditahan sistem.")).pack(pady=20)

    def draw_producer_ui(self, user):
        header = ctk.CTkFrame(self, fg_color="#2C3E50", corner_radius=0, height=100)
        header.pack(fill="x")
        ctk.CTkLabel(header, text=f"🏪 Toko: {user['nama']}", font=("Arial Bold", 18), text_color="white").pack(side="left", padx=20, pady=25)
        ctk.CTkButton(header, text="Log Out", width=60, fg_color="#E74C3C", command=self.show_login_page).pack(side="right", padx=20)

        info_card = ctk.CTkFrame(self, fg_color="#27AE60", corner_radius=15)
        info_card.pack(fill="x", padx=20, pady=20)
        ctk.CTkLabel(info_card, text="Saldo Escrow: Rp 1.500.000", font=("Arial Bold", 16), text_color="white").pack(pady=15)

        ctk.CTkLabel(self, text="Verifikasi Kode Pengambilan", font=("Arial Bold", 14)).pack(pady=(10, 5))
        verify_f = ctk.CTkFrame(self, fg_color="white", corner_radius=15)
        verify_f.pack(fill="x", padx=20, pady=5)
        code_in = ctk.CTkEntry(verify_f, placeholder_text="Masukan Kode PS-XXX", fg_color="transparent", border_width=0)
        code_in.pack(side="left", fill="x", expand=True, padx=10)
        ctk.CTkButton(verify_f, text="Cairkan", width=80, command=lambda: messagebox.showinfo("Valid", "Kode Benar! Saldo ditambahkan.")).pack(side="right", padx=5, pady=5)

        ctk.CTkLabel(self, text="Manajemen Toko", font=("Arial Bold", 14)).pack(pady=(20, 5))
        for m in ["📦 Kelola Stok Produk", "⚡ Antrean Dokumen", "📊 Laporan Penjualan"]:
            btn = ctk.CTkButton(self, text=m, height=50, fg_color="white", text_color="black", hover_color="#DDD")
            btn.pack(fill="x", padx=20, pady=5)

if __name__ == "__main__":
    app = AtkGoApp()
    app.mainloop()