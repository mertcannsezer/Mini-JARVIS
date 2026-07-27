import os
import customtkinter as ctk
from PIL import Image


class CodeBlock(ctk.CTkFrame):

    def __init__(self, master, language="Text", code="", **kwargs):
        super().__init__(
            master,
            fg_color="#1E1E1E",
            corner_radius=10,
            **kwargs
        )

        self.code = code

        icon_path = os.path.join(
            "assets",
            "icons"
        )

        self.copy_icon = ctk.CTkImage(
            light_image=Image.open(os.path.join(icon_path, "copy.png")),
            dark_image=Image.open(os.path.join(icon_path, "copy.png")),
            size=(18, 18)
        )

        self.check_icon = ctk.CTkImage(
            light_image=Image.open(os.path.join(icon_path, "check.png")),
            dark_image=Image.open(os.path.join(icon_path, "check.png")),
            size=(18, 18)
        )

        # ================= HEADER =================

        header = ctk.CTkFrame(
            self,
            fg_color="#2A2A2A",
            corner_radius=10,
            height=35
        )
        header.pack(fill="x")

        header.grid_columnconfigure(0, weight=1)

        self.language_label = ctk.CTkLabel(
            header,
            text=language,
            font=("Consolas", 13, "bold")
        )
        self.language_label.grid(
            row=0,
            column=0,
            sticky="w",
            padx=10,
            pady=5
        )

        self.copy_button = ctk.CTkButton(
            header,
            text="",
            image=self.copy_icon,
            width=32,
            height=32,
            fg_color="transparent",
            hover_color="#3A3A3A",
            command=self.copy_code
        )

        self.copy_button.grid(
            row=0,
            column=1,
            padx=5
        )

        # ================= CODE =================

        self.code_box = ctk.CTkTextbox(
            self,
            wrap="none",
            fg_color="#1E1E1E",
            border_width=0,
            font=("Consolas", 13)
        )

        self.code_box.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(5, 10)
        )

        self.code_box.insert("1.0", code)
        self.code_box.configure(state="disabled")

    def copy_code(self):

        self.clipboard_clear()
        self.clipboard_append(self.code)

        self.copy_button.configure(
            image=self.check_icon
        )

        self.after(
            1000,
            lambda: self.copy_button.configure(
                image=self.copy_icon
            )
        )