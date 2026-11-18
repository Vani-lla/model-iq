class EmailClient:
    def __init__(self, addr, capacity):
        self.addr = addr
        self.capacity = capacity
        self.inbox = []

    def send_to(self, recv, content, size):
        if len(self.inbox) == self.capacity:
            return False
        else:
            self.inbox.append({'sender': self.addr, 'receiver': recv, 'content': content, 'size': size, 'time': datetime.now(), 'state': 'unread'})
            return True

    def fetch(self):
        if not self.inbox:
            return None
        else:
            email = self.inbox.pop(0)
            email['state'] = 'read'
            return email

    def is_full_with_one_more_email(self, size):
        return len(self.inbox) + 1 * size > self.capacity

    def get_occupied_size(self):
        return sum(email['size'] for email in self.inbox)

    def clear_inbox(self, size):
        while self.get_occupied_size() + size > self.capacity:
            self.inbox.pop(0)
        return len(self.inbox)
