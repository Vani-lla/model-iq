def _noisy_class_counts(self, y, random_state):
    """Compute noisy count of each unique class label in the target array.

    Parameters
    ----------
    y : array-like, shape (n_samples,)
        Target values.

    random_state : RandomState
        Controls the randomness of the model.  To obtain a deterministic behaviour during randomisation,
        ``random_state`` has to be fixed to an integer.

    Returns
    -------
    noisy_counts : array-like, shape (n_classes,)
        Noisy count of each class label.
    """
    # Get unique classes and their counts from y
    unique_classes, counts = np.unique(y, return_counts=True)

    # Initialize noisy counts array with zeros for all classes
    noisy_counts = np.zeros(len(self.classes_), dtype=np.float64)

    # Add noise using truncated geometric mechanism with 1/3 of epsilon budget
    epsilon_per_count = self.epsilon / 3
    total_samples = len(y)

    for cls, count in zip(unique_classes, counts):
        # Find index of this class in our full classes list
        idx = np.where(self.classes_ == cls)[0][0]

        # Add truncated geometric noise to the count with sensitivity 1,
        # lower bound 1, upper bound equal to total number of samples
        geometric_mechanism = GeometricTruncated(
            epsilon=epsilon_per_count,
            delta=0,
            sensitivity=1.0,
            lower=1,
            upper=total_samples,
            random_state=random_state
        )

        noisy_counts[idx] = geometric_mechanism.randomise(count)

    return noisy_counts
