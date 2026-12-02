def clip_to_bounds(array, bounds):
    """Clip the values in a numpy array to specified minimum and maximum bounds.

    Parameters
    ----------
    array : np.ndarray
        Array to be clipped.

    bounds : tuple
        Tuple of bounds of the form (min, max). `min` and `max` can either be scalars or 1-dimensional arrays.

    Returns
    -------
    array : np.ndarray
        The clipped array.

    """
    if not isinstance(array, np.ndarray):
        raise TypeError(f"Input array must be a numpy array, got {type(array)}.")
    
    lower, upper = check_bounds(bounds, shape=array.shape[1] if array.ndim > 1 else 1, min_separation=0.0)
    
    # Handle scalar bounds
    if np.isscalar(lower) and np.isscalar(upper):
        return np.clip(array, lower, upper)
    
    # Handle array bounds
    if array.ndim == 1:
        return np.clip(array, lower[0], upper[0])
    
    # For 2D arrays, clip each column with corresponding bounds
    clipped_array = array.copy()
    for i in range(array.shape[1]):
        clipped_array[:, i] = np.clip(array[:, i], lower[i], upper[i])
    
    return clipped_array
