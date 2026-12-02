def disconnect(self, receiver=None, name=None, sender=None):
    if receiver is not None:
        # Disconnect by receiver object reference
        self._receiver_list = [
            (n, r, s) for n, r, s in self._receiver_list
            if r != receiver
        ]
        # Update _receivers set based on remaining receivers
        self._receivers = {
            (n, s) for n, r, s in self._receiver_list
        }
    else:
        # Disconnect by name and sender
        if not name:
            raise ValueError('a receiver or a name must be provided')

        key = (name, sender)
        if key not in self._receivers:
            raise ValueError('receiver named %s for sender=%s not found.' %
                             (name, sender or 'any'))

        self._receivers.remove(key)
        self._receiver_list = [(n, r, s) for n, r, s in self._receiver_list
                               if (n, s) != key]
