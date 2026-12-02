def _noisy_class_counts(self, y, random_state):
    """Compute noisy class counts for differential privacy.

    Parameters
    ----------
    y : array-like, shape (n_samples,)
        Target values.

    random_state : RandomState
        Controls the randomness of the model.

    Returns
    -------
    noisy_class_counts : array-like, shape (n_classes,)
        Noisy count of each class.
    """
    # Get unique classes and their counts
    classes, counts = np.unique(y, return_counts=True)

    # Create noisy counts using truncated geometric mechanism
    noisy_counts = np.zeros_like(counts, dtype=np.float64)

    # Split epsilon between all classes (using 1/3 of total budget for class counts)
    n_classes = len(classes)
    n_samples = len(y)
    if n_classes > 0:
        local_epsilon = self.epsilon / 3

        # For each class count, add truncated geometric noise with sensitivity = 1
        for i, count in enumerate(counts):
            mech = GeometricTruncated(epsilon=local_epsilon, sensitivity=1,
                                    lower=1, upper=n_samples, random_state=random_state)
            noisy_counts[i] = mech.randomise(count)

    return noisy_counts
