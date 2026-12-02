def clip_to_bounds(array, bounds):
    """Clips the values in a numpy array to specified minimum and maximum bounds.

    Parameters
    ----------
    array : np.ndarray
        Array to be clipped.

    bounds : tuple
        Tuple of (min, max) bounds to clip the array values to.

    Returns
    -------
    array : np.ndarray
        The clipped array.

    """
    if not isinstance(array, np.ndarray):
        raise TypeError(f"Input array must be a numpy array, got {type(array)}.")

    lower, upper = bounds

    return np.clip(array, lower, upper)
