def decode_shift(s: str):
    return ''.join([chr(((ord(ch) - 5 - ord('a')) % 26) + ord('a')) for ch in s if ch.isalpha()]) + ''.join(ch for ch in s if not ch.isalpha())