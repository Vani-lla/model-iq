class Chat:
    def __init__(self):
        self.users = {}

    def add_user(self, username):
        if username in self.users:
            return False
        self.users[username] = []
        return True

    def remove_user(self, username):
        if username in self.users:
            del self.users[username]
            return True
        return False

    def send_message(self, sender, receiver, message):
        if sender not in self.users or receiver not in self.users:
            return False
        self.users[sender].append({'sender': sender, 'receiver': receiver, 'message': message, 'timestamp': datetime.now().isoformat()})
        return True

    def get_messages(self, username):
        if username in self.users:
            return [{'sender': sender, 'receiver': receiver, 'message': message, 'timestamp': timestamp} for sender, receiver, message, timestamp in self.users[username]]
        return []