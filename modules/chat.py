import customtkinter as ctk
from modules.bubble import ChatBubble


class ChatArea(ctk.CTkScrollableFrame):

    def __init__(self, master):
        super().__init__(
            master,
            fg_color="transparent"
        )

    def add_user(self, text):

        bubble = ChatBubble(
            self,
            text=text,
            is_user=True
        )

        bubble.pack(
            anchor="e",
            padx=20,
            pady=20,
        )

        self.after(50, lambda: self._parent_canvas.yview_moveto(1.0))

        return bubble

    def add_ai(self, text=""):

        bubble = ChatBubble(
            self,
            text=text,
            is_user=False
        )

        bubble.pack(
            anchor="w",
            padx=20,
            pady=20
        )

        self.after(50, lambda: self._parent_canvas.yview_moveto(1.0))

        return bubble