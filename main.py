import customtkinter as ctk
from modules.gui import JarvisGUI


def main():
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("green")

    app = JarvisGUI()
    app.mainloop()


if __name__ == "__main__":
    main()