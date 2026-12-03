class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email

class Admin(User):
    def __init__(self, username, email, access_level):
        super().__init__(username, email)
        self.access_level = access_level

    def info(self):
        print(f"Admin: {self.username} | Email: {self.email} | Access: {self.access_level}")

admin = Admin("dev_root", "admin@example.com", "Full Control")
admin.info()
