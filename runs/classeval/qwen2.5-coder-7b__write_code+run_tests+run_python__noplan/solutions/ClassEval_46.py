class Interpolation:
    def __init__(self):
        pass

    @staticmethod
    def interpolate_1d(x, y, x_interp):
        y_interp = []
        for xi, yi in zip(x, y):
            for xi_interp in x_interp:
                if xi_interp <= xi:
                    y_interp.append(yi)
                else:
                    y_interp.append(yi + (yi - y[x.index(xi)]) * (xi_interp - xi) / (xi - x[x.index(xi) - 1]))
        return y_interp

    @staticmethod
    def interpolate_2d(x, y, z, x_interp, y_interp):
        z_interp = []
        for xi, yi, zi in zip(x, y, z):
            for xi_interp, yi_interp in zip(x_interp, y_interp):
                if xi_interp <= xi and yi_interp <= yi:
                    z_interp.append(zi)
                else:
                    z_interp.append(zi + (zi - z[x.index(xi)][y.index(yi)]) * (xi_interp - xi) / (xi - x[x.index(xi) - 1]) + (zi - z[x.index(xi)][y.index(yi)]) * (yi_interp - yi) / (yi - y[y.index(yi) - 1]))
        return z_interp
