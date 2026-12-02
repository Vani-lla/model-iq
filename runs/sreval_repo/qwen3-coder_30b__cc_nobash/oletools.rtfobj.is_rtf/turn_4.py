def is_rtf(arg, treat_str_as_data=False):
    RTF_MAGIC = b'{\\rtf1'
    UNICODE_TYPE = str
    magic_len = len(RTF_MAGIC)

    if isinstance(arg, str):      # could be bytes, but we assume file name
        if treat_str_as_data:
            try:
                return arg[:magic_len].encode('ascii', errors='strict') == RTF_MAGIC
            except UnicodeError:
                return False
        else:
            with open(arg, 'rb') as reader:
                return reader.read(len(RTF_MAGIC)) == RTF_MAGIC

    return False  # Only implement string handling with treat_str_as_data parameter
