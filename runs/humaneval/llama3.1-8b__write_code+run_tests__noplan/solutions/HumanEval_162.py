def string_to_md5(text):
    if text == '' or text is None:
        return None
    import hashlib
    return hashlib.md5(text.encode()).hexdigest()
