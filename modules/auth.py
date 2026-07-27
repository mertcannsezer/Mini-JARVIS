import bcrypt

from modules.database import Database


class Auth:
    def __init__(self):
        self.db = Database()

    def hash_password(self, password):
        return bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt()
        ).decode()

    def verify_password(self, password, password_hash):
        return bcrypt.checkpw(
            password.encode(),
            password_hash.encode()
        )
    def register(self, username, email, password):
        # Aynı kullanıcı adı var mı?
        if self.db.get_user_by_username(username):
            return False, "Bu kullanıcı adı zaten kullanılıyor."

        # Aynı e-posta var mı?
        if self.db.get_user_by_email(email):
            return False, "Bu e-posta zaten kayıtlı."

        # Şifreyi hashle
        password_hash = self.hash_password(password)

        # Kullanıcıyı oluştur
        self.db.create_user(
            username,
            email,
            password_hash
        )

        return True, "Kayıt başarılı."
    
    def login(self, email, password):
        user = self.db.get_user_by_email(email)

        if not user:
            return False, "Kullanıcı bulunamadı."

        if not self.verify_password(password, user["password_hash"]):
            return False, "Şifre yanlış."

        self.db.update_last_login(user["id"])

        return True, user