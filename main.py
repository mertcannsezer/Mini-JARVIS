import customtkinter as ctk
from modules.gui import JarvisGUI
from modules.database import Database

db = Database()
print("Database hazır.")
db.close()

def main():
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("green")

    app = JarvisGUI()
    app.mainloop()


if __name__ == "__main__":
    main()