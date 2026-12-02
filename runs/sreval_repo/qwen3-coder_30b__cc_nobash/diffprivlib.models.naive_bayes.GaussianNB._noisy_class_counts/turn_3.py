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

    # Adjust counts so they sum to total_samples while maintaining bounds
    current_sum = np.sum(noisy_counts)
    if current_sum > 0:
        # Normalize the counts to sum to total_samples
        # This approach maintains the relative proportions but ensures exact sum
        noisy_counts = (noisy_counts / current_sum) * total_samples

        # Ensure all values are integers and within bounds
        noisy_counts = np.round(noisy_counts)

        # Adjust to ensure exact sum
        diff = total_samples - np.sum(noisy_counts)
        if diff != 0:
            # Find the index with the largest fractional part and adjust it
            fractional_parts = noisy_counts - np.floor(noisy_counts)
            idx_to_adjust = np.argmax(fractional_parts)
            noisy_counts[idx_to_adjust] += diff

    return noisy_counts
