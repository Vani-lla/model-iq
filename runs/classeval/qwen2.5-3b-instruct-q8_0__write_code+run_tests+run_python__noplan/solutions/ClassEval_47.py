class IPAddress:
    def __init__(self, ip_address):
        self.ip_address = ip_address

    def is_valid(self):
        octets = self.ip_address.split('.
        if len(octets) != 4:
            return False
        for octet in octets:
            if not octet.isdigit():
                return False
            if int(octet) < 0 or int(octet) > 255:
                return False
        return True

    def get_octets(self):
        octets = self.ip_address.split('.
        return octets

    def get_binary(self):
        binary_octets = []
        for octet in self.get_octets():
            binary_octet = bin(int(octet))[2:].zfill(8)
            binary_octets.append(binary_octet)
        return '.'.join(binary_octets)