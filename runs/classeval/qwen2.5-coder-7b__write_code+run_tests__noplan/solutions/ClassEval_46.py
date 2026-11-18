class Interpolation:
    def __init__(self):
        pass

    @staticmethod
    def interpolate_1d(x, y, x_interp):
        y_interp = []
        for xi, yi in zip(x, y):
            for xi_interp in x_interp:
                if xi <= xi_interp <= xi + 1:
                    y_interp.append(yi + (yi + 1 - yi) * (xi_interp - xi) / (xi + 1 - xi))
                else:
                    y_interp.append(yi)
        return y_interp

    @staticmethod
    def interpolate_2d(x, y, z, x_interp, y_interp):
        z_interp = []
        for xi, yi, zi in zip(x, y, z):
            for xi_interp in x_interp:
                for yi_interp in y_interp:
                    if xi <= xi_interp <= xi + 1 and yi <= yi_interp <= yi + 1:
                        z_interp.append(zi + (zi + 1 - zi) * (xi_interp - xi) / (xi + 1 - xi) + (zi + 1 - zi) * (yi_interp - yi) / (yi + 1 - yi) + (zi + 1 - zi) * (xi_interp - xi) / (xi + 1 - xi) * (yi_interp - yi) / (yi + 1 - yi))
                    else:
                        z_interp.append(zi)
        return z_interp