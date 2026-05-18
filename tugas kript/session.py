class Session:
    def __init__(self):
        self.current_user = None

    def set_user(self, user_data):
        self.current_user = user_data

    def get_user(self):
        return self.current_user

    def logout(self):
        self.current_user = None