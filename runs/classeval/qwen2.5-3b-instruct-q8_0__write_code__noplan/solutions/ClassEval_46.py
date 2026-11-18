class Interpolation:
    
    @staticmethod
    def interpolate_1d(x, y, x_interp):
        import numpy as np
        idx = np.searchsorted(x, x_interp, side='right') - np.searchsorted(x, x_interp, side='left')
        y_interp = (y[idx] - y[idx-1]) / (x[idx] - x[idx-1]) * (x_interp - x[idx-1]) + y[idx-1]
        return y_interp

    @staticmethod
    def interpolate_2d(x, y, z, x_interp, y_interp):
        import numpy as np
        idx_x = np.searchsorted(x, x_interp, side='right') - np.searchsorted(x, x_interp, side='left')
        idx_y = np.searchsorted(y, y_interp, side='right') - np.searchsorted(y, y_interp, side='left')
        z_interp = (z[idx_y, idx_x] - z[idx_y, idx_x-1]) / (x[idx_x] - x[idx_x-1]) * (x_interp - x[idx_x-1]) + z[idx_y, idx_x-1]
        return z_interp