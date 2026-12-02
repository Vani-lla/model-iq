def clip_to_bounds(array, bounds):
    """Clips the values in a numpy array to specified minimum and maximum bounds.

    Parameters
    ----------
    array : np.ndarray
        Array to be clipped.

    bounds : tuple
        Tuple of (min, max) bounds to clip the array values to. If scalar bounds are provided,
        all features will be clipped to these bounds. If per-feature bounds are provided,
        the array must be 2-dimensional and the bounds must match the number of features.

    Returns
    -------
    array : np.ndarray
        The clipped array.

    """
    if not isinstance(array, np.ndarray):
        raise TypeError(f"Input array must be a numpy array, got {type(array)}.")

    lower, upper = bounds

    # Check if bounds are scalar (same for all features)
    if np.isscalar(lower) and np.isscalar(upper):
        # Scalar bounds - clip all values with the same bounds
        return np.clip(array, lower, upper)
    else:
        # Per-feature bounds - array must be 2-dimensional
        if array.ndim != 2:
            raise ValueError("Array must be 2-dimensional when per-feature bounds are provided")

        # Convert to numpy arrays for easier handling
        lower = np.asarray(lower)
        upper = np.asarray(upper)

        # Check that bounds have the same shape as number of features in array
        n_features = array.shape[1]
        if lower.size != n_features or upper.size != n_features:
            raise ValueError(f"Number of bounds ({lower.size}) must match number of features ({n_features})")

        # Clip each feature with its corresponding bound
        return np.clip(array, lower, upper)
