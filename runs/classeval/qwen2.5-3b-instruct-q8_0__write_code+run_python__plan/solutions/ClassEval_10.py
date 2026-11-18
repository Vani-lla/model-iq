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
        ascii_string = ''.join(chr(int(self.binary_string[i*8:(i+1)*8], 2)) for i in range(len(self.binary_string) // 8))
        return ascii_string

    def convert_to_utf8(self):
        utf8_string = ''.join(chr(int(self.binary_string[i*8:(i+1)*8], 2)) for i in range(len(self.binary_string) // 8))
        return utf8_string