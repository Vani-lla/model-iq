class SignInSystem:
    def __init__(self):
        self.users = {}

    def add_user(self, username):
        if username not in self.users:
            self.users[username] = False
            return True
        return False

    def sign_in(self, username):
        if username in self.users:
            self.users[username] = True
            return True
        return False

    def check_sign_in(self, username):
        return username in self.users and self.users[username]

    def all_signed_in(self):
        return all(self.users[username] for username in self.users)

    def all_not_signed_in(self):
        return [username for username in self.users if not self.users[username]]