import threading
import time
import customtkinter as ctk

from tracemalloc import start
from modules.sidebar import Sidebar
from modules.ai import stream_ai
from modules.chat import ChatArea


class JarvisGUI(ctk.CTk):

    def __init__(self, user=None):
        super().__init__()

        self.user = user

        self.title("Mini JARVIS")
        self.geometry("1500x850")
        self.minsize(1200, 700)

        self.configure(fg_color="#071B12")

        self.build_ui()

    def build_ui(self):

        # ---------------- Sol Panel ----------------

        self.sidebar = Sidebar(self)
        self.sidebar.pack(side="left", fill="y")

        # ---------------- Sağ Panel ----------------

        self.right = ctk.CTkFrame(
            self,
            fg_color="#081A13",
            corner_radius=0
        )
        self.right.pack(side="left", fill="both", expand=True)

        self.title_label = ctk.CTkLabel(
            self.right,
            text="Mini JARVIS",
            font=("Arial", 28, "bold"),
            text_color="#59FF9A"
        )
        self.title_label.pack(pady=(30, 20))

        self.chat = ChatArea(self.right)

        self.chat.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(20, 20)
)

        # ---------------- Alt Panel ----------------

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

        self.send_button = ctk.CTkButton(
            self.bottom,
            text="Gönder",
            width=120,
            height=45,
            command=self.send_message
        )

        self.send_button.pack(
            side="left",
            padx=(10, 0)
        )

    # ====================================================

    def send_message(self):

        message = self.entry.get().strip()

        if not message:
            return

        self.chat.add_user(message)

        self.entry.delete(0, "end")

        threading.Thread(
            target=self.get_ai_response,
            args=(message,),
            daemon=True
        ).start()

    # ====================================================

    def get_ai_response(self, message):
        start = time.perf_counter()
        bubble_holder = {}

        def create():
            bubble_holder["bubble"] = self.chat.add_ai("")

        self.after(0, create)

        while "bubble" not in bubble_holder:
            threading.Event().wait(0.01)

        ai_bubble = bubble_holder["bubble"]

        for chunk in stream_ai(message):
            self.after(
                0,
                lambda c=chunk: ai_bubble.append(c)
            )

        elapsed = time.perf_counter() - start

        self.after(
            0,
            lambda t=elapsed: self.sidebar.set_latency(t)
        )