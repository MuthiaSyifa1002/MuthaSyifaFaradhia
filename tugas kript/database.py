import json
import os

class Database:
    def __init__(self):
        self.users_file = "users.json"
        if not os.path.exists(self.users_file):
            with open(self.users_file, "w") as f:
                json.dump({}, f)

    def save_user(self, email, data):
        users = self.get_all_users()
        users[email] = data
        with open(self.users_file, "w") as f:
            json.dump(users, f, indent=4)

    def check_user(self, email):
        users = self.get_all_users()
        return users.get(email)

    def get_all_users(self):
        with open(self.users_file, "r") as f:
            return json.load(f)

    def get_all_products(self):
        return []