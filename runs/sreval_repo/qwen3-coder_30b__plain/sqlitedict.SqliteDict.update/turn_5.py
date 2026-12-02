def update(self, items=(), **kwds):
    if self.flag == 'r':
        raise RuntimeError('Refusing to update read-only SqliteDict')

    try:
        items = items.items()
    except AttributeError:
        pass
    items = [(self.encode_key(k), self.encode(v)) for k, v in items]

    # Process keyword arguments recursively using the same logic
    if kwds:
        kwds_items = [(self.encode_key(k), self.encode(v)) for k, v in kwds.items()]
        items.extend(kwds_items)

    UPDATE_ITEMS = 'REPLACE INTO "%s" (key, value) VALUES (?, ?)' % self.tablename
    self.conn.executemany(UPDATE_ITEMS, items)
    
    if self.autocommit:
        self.commit()
