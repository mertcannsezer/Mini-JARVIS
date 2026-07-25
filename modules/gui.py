import customtkinter as ctk
import threading

from modules.sidebar import Sidebar
from modules.ai import ask_gemini


class JarvisGUI(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Mini JARVIS")
        self.geometry("1500x850")
        self.minsize(1200, 700)

        self.configure(fg_color="#071B12")

        self.build_ui()

    def build_ui(self):

        # =========================
        # SOL PANEL
        # =========================

        self.sidebar = Sidebar(self)
        self.sidebar.pack(side="left", fill="y")

        # =========================
        # SAĞ PANEL
        # =========================

        self.right = ctk.CTkFrame(
            self,
            fg_color="#081A13",
            corner_radius=0
        )

        self.right.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Başlık

        self.title_label = ctk.CTkLabel(
            self.right,
            text="Mini JARVIS",
            font=("Arial", 28, "bold"),
            text_color="#59FF9A"
        )

        self.title_label.pack(pady=(20, 10))

        # Sohbet

        self.chat = ctk.CTkTextbox(
            self.right,
            font=("Consolas", 16),
            corner_radius=15
        )

        self.chat.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        self.chat.insert(
            "end",
            "🤖 Mini JARVIS başlatıldı...\n\n"
        )

        # Alt Panel

        self.bottom = ctk.CTkFrame(
            self.right,
            fg_color="transparent"
        )

        self.bottom.pack(
            fill="x",
            padx=20,
            pady=(0, 20)
        )

        self.entry = ctk.CTkEntry(
            self.bottom,
            placeholder_text="Mesajınızı yazın...",
            height=45
        )

        self.entry.pack(
            side="left",
            fill="x",
            expand=True
        )

        self.entry.bind(
            "<Return>",
            lambda event: self.send_message()
        )

        self.send = ctk.CTkButton(
            self.bottom,
            text="Gönder",
            width=120,
            height=45,
            corner_radius=15,
            command=self.send_message
        )

        self.send.pack(
            side="left",
            padx=(10, 0)
        )

    # ===================================

    def send_message(self):

        message = self.entry.get().strip()

        if not message:
            return

        self.chat.insert(
            "end",
            f"👤 Sen:\n{message}\n\n"
        )

        self.chat.see("end")

        self.entry.delete(0, "end")

        threading.Thread(
            target=self.get_ai_response,
            args=(message,),
            daemon=True
        ).start()

    # ===================================

    def get_ai_response(self, message):

        answer = ask_gemini(message)

        self.after(
            0,
            lambda: self.show_response(answer)
        )

    # ===================================

    def show_response(self, answer):

        self.chat.insert(
            "end",
            f"🤖 JARVIS:\n{answer}\n\n"
        )

        self.chat.see("end")