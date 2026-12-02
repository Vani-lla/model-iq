def disconnect(self, receiver=None, name=None, sender=None):
    if not (receiver or name):
        raise ValueError('a receiver or a name must be provided')
    
    # If we have a receiver object, find its name
    if receiver and not name:
        # Look up the name of this receiver
        found = False
        for stored_name, stored_receiver, stored_sender in self._receiver_list:
            if stored_receiver is receiver and stored_sender == sender:
                name = stored_name
                found = True
                break
        if not found:
            raise ValueError('receiver %s not found.' % receiver)
    
    # Now disconnect by name (existing logic)
    key = (name, sender)
    if key not in self._receivers:
        raise ValueError('receiver named %s for sender=%s not found.' %
                         (name, sender or 'any'))

    self._receivers.remove(key)
    self._receiver_list = [(n, r, s) for n, r, s in self._receiver_list
                           if (n, s) != key]
