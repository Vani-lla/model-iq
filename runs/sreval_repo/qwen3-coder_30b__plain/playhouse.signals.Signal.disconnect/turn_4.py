def disconnect(self, receiver=None, name=None, sender=None):
    if receiver:
        name = name or receiver.__name__
    if not name:
        raise ValueError('a receiver or a name must be provided')

    key = (name, sender)
    if key not in self._receivers:
        # If sender is None, we want to remove all entries with this name
        if sender is None:
            # Remove all entries with this name regardless of sender
            keys_to_remove = [(n, s) for n, r, s in self._receiver_list if n == name]
            for k in keys_to_remove:
                self._receivers.discard(k)
            self._receiver_list = [(n, r, s) for n, r, s in self._receiver_list
                                   if n != name]
        else:
            raise ValueError('receiver named %s for sender=%s not found.' %
                             (name, sender or 'any'))
    else:
        # Sender was provided and exists
        self._receivers.remove(key)
        self._receiver_list = [(n, r, s) for n, r, s in self._receiver_list
                               if (n, s) != key]
