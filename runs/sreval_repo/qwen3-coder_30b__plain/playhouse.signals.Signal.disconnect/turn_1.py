def disconnect(self, receiver=None, name=None, sender=None):
    """
    Disconnect a receiver from a Signal instance.
    
    Args:
        receiver: The receiver function to disconnect
        name: The name of the receiver (if not provided, uses receiver.__name__)
        sender: The sender to disconnect from (if not provided, disconnects from any sender)
    """
    name = name or receiver.__name__
    key = (name, sender)
    
    if key in self._receivers:
        self._receivers.remove(key)
        # Remove all matching receivers from the list
        self._receiver_list = [
            (n, r, s) for n, r, s in self._receiver_list 
            if not (n == name and s == sender)
        ]
    else:
        raise ValueError('receiver named %s (for sender=%s) not connected' % (name, sender or 'any'))
