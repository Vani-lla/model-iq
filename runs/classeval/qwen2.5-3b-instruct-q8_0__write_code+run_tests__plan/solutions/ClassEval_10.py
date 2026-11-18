class BinaryDataProcessor:
    def __init__(self, binary_string):
        self.binary_string = binary_string
        self.clean_non_binary_chars()

    def clean_non_binary_chars(self):
        self.binary_string = ''.join([char for char in self.binary_string if char in '01'])

    def calculate_binary_info(self):
        zeroes = self.binary_string.count('0')
        ones = self.binary_string.count('1')
        total_length = len(self.binary_string)
        return {'Zeroes': zeroes / total_length, 'Ones': ones / total_length, 'Bit length': total_length}

    def convert_to_ascii(self):
        ascii_bytes = bytes.fromhex(self.binary_string)
        return ascii_bytes.decode()

    def convert_to_utf8(self):
        utf8_bytes = bytes.fromhex(self.binary_string)
        return utf8_bytes.decode()