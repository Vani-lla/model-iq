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

    # Add Laplace noise to each count - using the full epsilon budget for each count
    for cls, count in zip(unique_classes, counts):
        # Find index of this class in our full classes list
        idx = np.where(self.classes_ == cls)[0][0]

        # Add Laplace noise to the count with sensitivity 1
        laplace_mechanism = LaplaceTruncated(
            epsilon=self.epsilon,
            delta=0,
            sensitivity=1.0,
            lower=0,
            upper=np.inf,
            random_state=random_state
        )

        noisy_counts[idx] = laplace_mechanism.randomise(count)

    return noisy_counts
