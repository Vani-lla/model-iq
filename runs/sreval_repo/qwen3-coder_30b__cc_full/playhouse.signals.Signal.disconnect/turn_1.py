def disconnect(self, receiver=None, name=None, sender=None):
    key = (name, sender)
    if key in self._receivers:
        self._receivers.remove(key)
        # Remove all matching receivers from the list
        self._receiver_list = [
            (n, r, s) for n, r, s in self._receiver_list
            if not (n == name and s == sender)
        ]
