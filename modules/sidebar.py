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
        # Boş Alan
        # ------------------------

        self.space = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.space.pack(expand=True, fill="both")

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