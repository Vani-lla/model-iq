class BitStatusUtil:
    @staticmethod
    def add(states, stat):
        if not (0 <= states < 2**32 and 0 <= stat < 2**32):
            raise ValueError('States and stat must be within the range of 0 to 2^32 - 1')
        return states | stat

    @staticmethod
    def has(states, stat):
        if not (0 <= states < 2**32 and 0 <= stat < 2**32):
            raise ValueError('States and stat must be within the range of 0 to 2^32 - 1')
        return bool(states & stat)

    @staticmethod
    def remove(states, stat):
        if not (0 <= states < 2**32 and 0 <= stat < 2**32):
            raise ValueError('States and stat must be within the range of 0 to 2^32 - 1')
        return states & (states - 1)

    @staticmethod
    def check(args):
        if not all(0 <= arg < 2**32 for arg in args):
            raise ValueError('All arguments must be within the range of 0 to 2^32 - 1')
        if len(args) % 2 != 0:
            raise ValueError('The number of arguments must be even')
