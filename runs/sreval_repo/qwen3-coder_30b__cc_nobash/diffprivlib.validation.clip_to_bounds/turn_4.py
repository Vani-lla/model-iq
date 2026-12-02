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

    # Handle scalar bounds (same for all features)
    if np.isscalar(lower) and np.isscalar(upper):
        return np.clip(array, lower, upper)

    # Handle per-feature bounds
    lower = np.asarray(lower)
    upper = np.asarray(upper)

    # For per-feature bounds, array must be 2-dimensional
    if array.ndim != 2:
        raise ValueError("Array must be 2-dimensional when using per-feature bounds")

    # Check that bounds match the number of features
    n_features = array.shape[1]
    if lower.size != n_features or upper.size != n_features:
        raise ValueError(f"Number of bounds ({lower.size}) must match number of features ({n_features})")

    # Clip each column independently using corresponding bounds
    clipped_array = array.copy()
    for i in range(n_features):
        clipped_array[:, i] = np.clip(array[:, i], lower[i], upper[i])

    return clipped_array
