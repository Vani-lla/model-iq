def disconnect(self, receiver=None, name=None, sender=None):
    if receiver is None and name is None:
        raise ValueError('Either a receiver function or a name must be provided to disconnect.')

    if receiver is not None:
        # Remove by receiver function reference
        self._receiver_list = [
            (n, r, s) for n, r, s in self._receiver_list
            if r != receiver
        ]
        # Update _receivers set - rebuild it since we don't know which specific entries to remove
        new_receivers = set()
        for n, r, s in self._receiver_list:
            new_receivers.add((n, s))
        self._receivers = new_receivers
    elif name is not None:
        # Remove by name (and optionally sender)
        to_remove = []
        for n, s in self._receivers:
            if n == name and (sender is None or s == sender):
                to_remove.append((n, s))

        for key in to_remove:
            self._receivers.discard(key)

        # Remove all matching receivers from the list
        self._receiver_list = [
            (n, r, s) for n, r, s in self._receiver_list
            if not (n == name and (sender is None or s == sender))
        ]
