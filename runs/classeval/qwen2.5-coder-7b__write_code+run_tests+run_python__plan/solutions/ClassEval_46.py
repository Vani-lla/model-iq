class Interpolation:
    def __init__(self):
        pass

    @staticmethod
    def interpolate_1d(x, y, x_interp):
        y_interp = []
        for xi, yi, xi_interp in zip(x, y, x_interp):
            y_interp.append(yi + (xi_interp - xi) * (yi - yi) / (x[1] - x[0]))
        return y_interp

    @staticmethod
    def interpolate_2d(x, y, z, x_interp, y_interp):
        z_interp = []
        for xi, yi, zi, xi_interp, yi_interp in zip(x, y, z, x_interp, y_interp):
            z_interp.append(zi + (xi_interp - xi) * (zi - zi) / (x[1] - x[0]) + (yi_interp - yi) * (zi - zi) / (y[1] - y[0]))
        return z_interp
