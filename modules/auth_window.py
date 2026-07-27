import customtkinter as ctk

from modules.auth import Auth
from modules.gui import JarvisGUI


class AuthWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.auth = Auth()

        self.title("Mini JARVIS")
        self.geometry("900x550")
        self.resizable(False, False)

        ctk.set_appearance_mode("dark")

        # Sol Panel
        self.left = ctk.CTkFrame(self, width=350, corner_radius=0)
        self.left.pack(side="left", fill="y")

        title = ctk.CTkLabel(
            self.left,
            text="MINI\nJARVIS",
            font=("Arial", 34, "bold")
        )
        title.place(relx=0.5, rely=0.35, anchor="center")

        subtitle = ctk.CTkLabel(
            self.left,
            text="Your Local AI Assistant",
            font=("Arial", 16)
        )
        subtitle.place(relx=0.5, rely=0.48, anchor="center")

        # Sağ Panel
        self.right = ctk.CTkFrame(self, fg_color="transparent")
        self.right.pack(side="right", expand=True, fill="both")


        heading = ctk.CTkLabel(
            self.right,
            text="Giriş Yap",
            font=("Arial", 28, "bold")
        )
        heading.pack(pady=(80, 30))

        self.email = ctk.CTkEntry(
            self.right,
            width=300,
            placeholder_text="E-posta"
        )
        self.email.pack(pady=10)

        self.password = ctk.CTkEntry(
            self.right,
            width=300,
            placeholder_text="Şifre",
            show="*"
        )
        self.password.pack(pady=10)

        self.message = ctk.CTkLabel(
            self.right,
            text="",
            text_color="red"
        )
        self.message.pack(pady=5)

        login_button = ctk.CTkButton(
            self.right,
            width=300,
            text="Giriş Yap",
            command=self.login
        )
        login_button.pack(pady=20)

        register_button = ctk.CTkButton(
            self.right,
            width=300,
            text="Kayıt Ol",
            fg_color="gray25",
            command=self.show_register
        )
        register_button.pack()


    def show_login(self):

        # Sağ paneli temizle
        for widget in self.right.winfo_children():
            widget.destroy()

        heading = ctk.CTkLabel(
            self.right,
            text="Giriş Yap",
            font=("Arial", 28, "bold")
        )
        heading.pack(pady=(80, 30))

        self.email = ctk.CTkEntry(
            self.right,
            width=300,
            placeholder_text="E-posta"
        )
        self.email.pack(pady=10)

        self.password = ctk.CTkEntry(
            self.right,
            width=300,
            placeholder_text="Şifre",
            show="*"
        )
        self.password.pack(pady=10)

        self.message = ctk.CTkLabel(
            self.right,
            text="",
            text_color="red"
        )
        self.message.pack(pady=5)

        login_button = ctk.CTkButton(
            self.right,
            width=300,
            text="Giriş Yap",
            command=self.login
        )
        login_button.pack(pady=20)

        register_button = ctk.CTkButton(
            self.right,
            width=300,
            text="Kayıt Ol",
            fg_color="gray25",
            command=self.show_register
        )
        register_button.pack()

    def login(self):

        email = self.email.get().strip()
        password = self.password.get()

        success, result = self.auth.login(email, password)

        if success:
            self.destroy()

            from modules.gui import JarvisGUI

            app = JarvisGUI(result)
            app.mainloop()

            # Bir sonraki adımda:
            # self.destroy()
            # MainGUI(result)

        else:
            self.message.configure(
                text=result,
                text_color="red"
            )

    def show_register(self):

        # Sağ paneli temizle
        for widget in self.right.winfo_children():
            widget.destroy()

        heading = ctk.CTkLabel(
            self.right,
            text="Kayıt Ol",
            font=("Arial", 28, "bold")
        )
        heading.pack(pady=(50, 30))

        self.username = ctk.CTkEntry(
            self.right,
            width=300,
            placeholder_text="Kullanıcı Adı"
        )
        self.username.pack(pady=10)

        self.email = ctk.CTkEntry(
            self.right,
            width=300,
            placeholder_text="E-posta"
        )
        self.email.pack(pady=10)

        self.password = ctk.CTkEntry(
            self.right,
            width=300,
            placeholder_text="Şifre",
            show="*"
        )
        self.password.pack(pady=10)

        self.confirm = ctk.CTkEntry(
            self.right,
            width=300,
            placeholder_text="Şifre Tekrar",
            show="*"
        )
        self.confirm.pack(pady=10)

        self.register_message = ctk.CTkLabel(
            self.right,
            text="",
            text_color="red"
        )
        self.register_message.pack(pady=5)

        register_button = ctk.CTkButton(
            self.right,
            width=300,
            text="Kayıt Ol",
            command=self.register
        )
        register_button.pack(pady=20)

        back_button = ctk.CTkButton(
            self.right,
            width=300,
            text="← Giriş Yap",
            fg_color="gray25",
            command=self.show_login
        )
        back_button.pack()

    def register(self):

        username = self.username.get().strip()
        email = self.email.get().strip()
        password = self.password.get()
        confirm = self.confirm.get()

        if password != confirm:
            self.register_message.configure(
                text="Şifreler eşleşmiyor."
            )
            return

        success, result = self.auth.register(
            username,
            email,
            password
        )

        if success:
            self.register_message.configure(
                text=result,
                text_color="green"
            )
        else:
            self.register_message.configure(
                text=result,
                text_color="red"
            )