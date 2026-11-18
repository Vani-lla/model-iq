def string_to_md5(text):
    import hashlib
    if text == '':
        return None
    else:
        md5_hash = hashlib.md5(text.encode()).hexdigest()
        return md5_hash