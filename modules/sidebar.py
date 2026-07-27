import os
import customtkinter as ctk
from datetime import datetime


class Sidebar(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(
            master,
            width=320,
            fg_color="#0B2018",
            corner_radius=0
        )

        self.pack_propagate(False)

        self.build_sidebar()
        self.update_clock()

    def build_sidebar(self):

        # ------------------------
        # Logo Alanı
        # ------------------------

        self.logo_frame = ctk.CTkFrame(
            self,
            width=180,
            height=180,
            corner_radius=90,
            fg_color="#123528",
            border_width=2,
            border_color="#3CFF91"
        )

        self.logo_frame.pack(pady=(40, 15))
        self.logo_frame.pack_propagate(False)

        self.logo = ctk.CTkLabel(
            self.logo_frame,
            text="J\nA\nR\nV\nI\nS",
            font=("Arial", 18, "bold"),
            text_color="#59FF9A",
            justify="center"
        )

        self.logo.place(relx=0.5, rely=0.5, anchor="center")

        # ------------------------
        # Başlık
        # ------------------------

        self.title = ctk.CTkLabel(
            self,
            text="MINI JARVIS",
            font=("Arial", 26, "bold"),
            text_color="#59FF9A"
        )

        self.title.pack(pady=(0, 30))

        # ------------------------
        # Mikrofon Butonu
        # ------------------------

        self.mic_button = ctk.CTkButton(
            self,
            text="🎤  KONUŞ",
            width=240,
            height=55,
            corner_radius=30,
            fg_color="#14A44D",
            hover_color="#1AC25B",
            font=("Arial", 18, "bold")
        )

        self.mic_button.pack(pady=20)

        # ------------------------
        # Versiyon
        # ------------------------

        ctk.FontManager.load_font(
            os.path.join("assets", "fonts", "Caveat-Regular.ttf")
        )

        self.version_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.version_frame.pack(expand=True)

        self.version_title = ctk.CTkLabel(
            self.version_frame,
            text="MINI JARVIS",
            font=("Arial", 20, "bold"),
            text_color="white"
        )

        self.version_title.pack()

        self.version = ctk.CTkLabel(
            self.version_frame,
            text="v1.1",
            font=("Caveat", 70),
            text_color="#39FF88"
        )

        self.line = ctk.CTkFrame(
        self.version_frame,
            width=120,
            height=2,
            fg_color="#39FF88"
        )

        self.version.pack(pady=(0, 8))
        self.line.pack(pady=(1, 0))
        
        # ------------------------
        # Status Panel
        # ------------------------

        self.status_card = ctk.CTkFrame(
            self,
            width=260,
            corner_radius=20,
            fg_color="#112C21"
        )

        self.status_card.pack(pady=(25, 10), padx=15, fill="x")

        self.status_title = ctk.CTkLabel(
        self.status_card,
            text="SYSTEM STATUS",
            font=("Arial", 16, "bold"),
            text_color="#59FF9A"
        )
        self.status_title.pack(pady=(12, 8))

        self.status = ctk.CTkLabel(
            self.status_card,
            text="🟢 ONLINE",
            font=("Consolas", 15, "bold"),
            text_color="#59FF9A"
        )
        self.status.pack()

        self.model = ctk.CTkLabel(
            self.status_card,
            text="Model : qwen2.5:7b",
            font=("Consolas", 14),
            text_color="white"
        )
        self.model.pack(pady=(8, 0))

        self.version_info = ctk.CTkLabel(
        self.status_card,
            text="Version : v1.1",
            font=("Consolas", 14),
            text_color="#59FF9A"
        )
        self.version_info.pack()

        self.latency = ctk.CTkLabel(
            self.status_card,
            text="Latency : --",
            font=("Consolas", 14),
            text_color="white"
        )
        self.latency.pack(pady=(0, 12))

        # ------------------------
        # Saat Kartı
        # ------------------------

        self.clock_card = ctk.CTkFrame(
            self,
            width=260,
            height=90,
            corner_radius=20,
            fg_color="#112C21"
        )

        self.clock_card.pack(pady=25)

        self.clock = ctk.CTkLabel(
            self.clock_card,
            text="00:00:00",
            font=("Consolas", 28, "bold"),
            text_color="white"
        )

        self.clock.pack(pady=(12, 0))

        self.date = ctk.CTkLabel(
            self.clock_card,
            text="01.01.2025",
            font=("Arial", 15),
            text_color="#A5B8AF"
        )

        self.date.pack()

    def update_clock(self):

        now = datetime.now()

        self.clock.configure(
        text=now.strftime("%H:%M:%S")
    )

        self.date.configure(
        text=now.strftime("%d.%m.%Y")
    )

        self.after(1000, self.update_clock)


    def set_latency(self, seconds: float):

        self.latency.configure(
        text=f"Latency : {seconds:.2f} s"
    )