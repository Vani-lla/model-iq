def add(self, name, val, after=None, before=None):
    # Only implement sequence parameter support
    if after is not None:
        if not is_nonstr_iter(after):
            after = (after,)
        # Just store the processed after parameter
        if not hasattr(self, 'processed_after'):
            self.processed_after = {}
        self.processed_after[name] = after
    
    if before is not None:
        if not is_nonstr_iter(before):
            before = (before,)
        # Just store the processed before parameter
        if not hasattr(self, 'processed_before'):
            self.processed_before = {}
        self.processed_before[name] = before

    # Handle special sentinel values FIRST and LAST
    if after is not None:
        # Check if any of the after values are sentinel values
        if self.first in after or self.last in after:
            # If FIRST is specified, place at beginning
            if self.first in after:
                self.names.insert(0, name)
                self.name2val[name] = val
                return
            # If LAST is specified, place at end (default behavior)
            elif self.last in after:
                self.names.append(name)
                self.name2val[name] = val
                return
    
    if before is not None:
        # Check if any of the before values are sentinel values
        if self.first in before or self.last in before:
            # If FIRST is specified, place at beginning (default behavior)
            if self.first in before:
                self.names.insert(0, name)
                self.name2val[name] = val
                return
            # If LAST is specified, place at end
            elif self.last in before:
                self.names.append(name)
                self.name2val[name] = val
                return
    
    # Default behavior for regular names
    self.names.append(name)
    self.name2val[name] = val
