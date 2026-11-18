import binascii


class BinaryDataProcessor:
    def __init__(self, binary_string):
        self.binary_string = binary_string
        self.clean_non_binary_chars()

    def clean_non_binary_chars(self):
        self.binary_string = ''.join(filter(lambda x: x in '01', self.binary_string))

    def calculate_binary_info(self):
        total_length = len(self.binary_string)
        zeroes = self.binary_string.count('0')
        ones = self.binary_string.count('1')
        return {
            'Zeroes': zeroes / total_length,
            'Ones': ones / total_length,
            'Bit length': total_length
        }

    def convert_to_ascii(self):
        return binascii.unhexlify(self.binary_string).decode('utf-8')

    def convert_to_utf8(self):
        return binascii.unhexlify(self.binary_string).decode('utf-8')