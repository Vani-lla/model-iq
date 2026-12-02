def is_rtf(arg, treat_str_as_data=False):
    RTF_MAGIC = b'{\\rtf1'
    magic_len = len(RTF_MAGIC)
    
    if isinstance(arg, str):      # could be bytes, but we assume file name
        if treat_str_as_data:
            try:
                # Try to encode the string as ASCII to check magic bytes
                encoded_arg = arg.encode('ascii', errors='strict')
                return encoded_arg[:magic_len] == RTF_MAGIC
            except UnicodeError:
                # Return False if encoding fails
                return False
        else:
            try:
                # Try to open file with UTF-8 encoding to handle Unicode paths
                with open(arg, 'rb') as reader:
                    return reader.read(len(RTF_MAGIC)) == RTF_MAGIC
            except (UnicodeError, IOError):
                # Return False for invalid encodings or file access errors
                return False
    
    # For bytes input or other types, return False
    return False
