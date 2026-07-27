import chunk
import customtkinter as ctk
from datetime import datetime
from modules.markdown import parse_markdown
from modules.codeblock import CodeBlock


class ChatBubble(ctk.CTkFrame):

    def __init__(self, master, text="", is_user=False):
        super().__init__(
            master,
            fg_color="#1E88E5" if is_user else "#153A2C",
            corner_radius=18
        )

        self.text = text

        title = "👤 Sen" if is_user else "🤖 Mini JARVIS"

        self.header = ctk.CTkLabel(
            self,
            text=title,
            font=("Segoe UI", 13, "bold"),
            anchor="w"
        )
        self.header.pack(
            anchor="w",
            padx=15,
            pady=(10, 0)
        )

        self.content = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.content.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(5, 5)
        )

        self.render()

        self.time = ctk.CTkLabel(
            self,
            text=datetime.now().strftime("%H:%M"),
            font=("Segoe UI", 11),
            text_color="gray80"
        )

        self.time.pack(
            anchor="e",
            padx=15,
            pady=(0, 10)
        )

    def set_text(self, text):
        self.text = text
        self.render()


    def append(self, chunk):
        self.text += chunk
        self.render()


    def render(self):

        # Eski widget'ları temizle
        for widget in self.content.winfo_children():
            widget.destroy()

        parts = parse_markdown(self.text)

        for part in parts:

            if part[0] == "text":

                txt = part[1].strip()

                if txt:
                    label = ctk.CTkLabel(
                        self.content,
                        text=txt,
                        justify="left",
                        anchor="w",
                        wraplength=420,
                        font=("Segoe UI", 15)
                    )

                    label.pack(
                        anchor="w",
                        fill="x",
                        pady=(0, 6)
                    )

            elif part[0] == "code":

                _, language, code = part

                block = CodeBlock(
                    self.content,
                    language=language,
                    code=code
                )

                block.pack(
                    fill="x",
                    pady=(5, 8)
                )