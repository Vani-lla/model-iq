class BitStatusUtil:
    @staticmethod
    def add(states, stat):
        if not (0 <= states < 2**32 and 0 <= stat < 2**32):
            raise ValueError('States or stat out of range')
        return states | stat

    @staticmethod
    def has(states, stat):
        if not (0 <= states < 2**32 and 0 <= stat < 2**32):
            raise ValueError('States or stat out of range')
        return bool(states & stat)

    @staticmethod
    def remove(states, stat):
        if not (0 <= states < 2**32 and 0 <= stat < 2**32):
            raise ValueError('States or stat out of range')
        return states & (states - 1)

    @staticmethod
    def check(args):
        if not all(0 <= arg < 2**32 for arg in args):
            raise ValueError('All arguments must be even and less than 2**32')