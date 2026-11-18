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
        if username in self.users:
            return self.users[username]
        return False

    def all_signed_in(self):
        return all(self.users[user] for user in self.users)

    def all_not_signed_in(self):
        return [user for user in self.users if not self.users[user]]