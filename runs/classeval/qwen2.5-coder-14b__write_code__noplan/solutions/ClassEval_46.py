import numpy as np
class Interpolation:
    def __init__(self):
        pass

    @staticmethod
    def interpolate_1d(x, y, x_interp):
        return np.interp(x_interp, x, y)

    @staticmethod
    def interpolate_2d(x, y, z, x_interp, y_interp):
        return np.interp(x_interp, x, np.interp(y_interp, y, z))