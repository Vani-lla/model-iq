class Interpolation:
    def __init__(self):
        pass

    @staticmethod
    def interpolate_1d(x, y, x_interp):
        y_interp = []
        for xi, yi in zip(x, y):
            for xi_interp in x_interp:
                if xi <= xi_interp <= x[x.index(xi) + 1]:
                    y_interp.append(yi + (yi + (y[x.index(xi) + 1] - yi) / (x[x.index(xi) + 1] - xi)) * (xi_interp - xi))
                else:
                    y_interp.append(None)
        return y_interp

    @staticmethod
    def interpolate_2d(x, y, z, x_interp, y_interp):
        z_interp = []
        for xi, yi, zi in zip(x, y, z):
            for xi_interp in x_interp:
                for yi_interp in y_interp:
                    if xi <= xi_interp <= x[x.index(xi) + 1] and yi <= yi_interp <= y[y.index(yi) + 1]:
                        z_interp.append(zi + (zi + (z[x.index(xi) + 1][y.index(yi) + 1] - zi) / (x[x.index(xi) + 1] - xi)) * (xi_interp - xi)) + (zi + (z[x.index(xi) + 1][y.index(yi) + 1] - zi) / (y[y.index(yi) + 1] - yi)) * (yi_interp - yi)) - (zi + (z[x.index(xi) + 1][y.index(yi) + 1] - zi) / (x[x.index(xi) + 1] - xi)) * (zi + (z[x.index(xi) + 1][y.index(yi) + 1] - zi) / (y[y.index(yi) + 1] - yi)) * (xi_interp - xi) * (yi_interp - yi))
                    else:
                        z_interp.append(None)
        return z_interp