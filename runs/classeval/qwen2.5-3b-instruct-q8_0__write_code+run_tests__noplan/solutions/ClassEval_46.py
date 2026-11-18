class Interpolation:
    
    @staticmethod
    def interpolate_1d(x, y, x_interp):
        return [y[i-1] + (y[i]-y[i-1])/(x[i]-x[i-1])*(x_interp-x[i-1]) if x[i]-x[i-1] != 0 else y[i] for i in range(1, len(x)) for x_interp in x_interp]

    @staticmethod
    def interpolate_2d(x, y, z, x_interp, y_interp):
        return [[[z[i-1][j-1] + (z[i][j]-z[i-1][j])/(x[i]-x[i-1])*(x_interp[i]-x[i-1]) + (z[i][j]-z[i-1][j])/(y[j]-y[j-1])*(y_interp[j]-y[j-1]) if x[i]-x[i-1] != 0 and y[j]-y[j-1] != 0 else z[i-1][j-1] for j in range(1, len(y))] for i in range(1, len(x))] for x_interp in x_interp for y_interp in y_interp]