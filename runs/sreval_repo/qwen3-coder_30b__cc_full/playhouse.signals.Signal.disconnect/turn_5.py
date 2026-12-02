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

        if sender is not None:
            # Disconnect only the specific receiver with this name and sender
            key = (name, sender)
            if key not in self._receivers:
                raise ValueError('receiver named %s for sender=%s not found.' %
                                 (name, sender or 'any'))

            self._receivers.remove(key)
            self._receiver_list = [(n, r, s) for n, r, s in self._receiver_list
                                   if (n, s) != key]
        else:
            # Disconnect all receivers with this name (regardless of sender)
            self._receiver_list = [
                (n, r, s) for n, r, s in self._receiver_list
                if n != name
            ]
            # Update _receivers set based on remaining receivers
            self._receivers = {
                (n, s) for n, r, s in self._receiver_list
            }
