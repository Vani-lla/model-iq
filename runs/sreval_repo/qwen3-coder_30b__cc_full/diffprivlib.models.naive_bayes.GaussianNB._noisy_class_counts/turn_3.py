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

        # Ensure the sum equals exactly n_samples by adjusting the counts
        current_sum = np.sum(noisy_counts)
        if current_sum > 0 and abs(current_sum - n_samples) > 1e-10:
            # Calculate difference to distribute
            diff = n_samples - current_sum

            # Distribute the difference among counts (simple approach: add to first few)
            if diff > 0:
                # Add 1 to first 'diff' elements (if diff is integer) or distribute as evenly as possible
                for i in range(min(int(diff), len(noisy_counts))):
                    noisy_counts[i] = min(noisy_counts[i] + 1, n_samples)
            else:
                # Subtract 1 from first 'abs(diff)' elements 
                for i in range(min(int(-diff), len(noisy_counts))):
                    noisy_counts[i] = max(noisy_counts[i] - 1, 1)

    # Convert to integers while ensuring bounds
    final_counts = np.round(noisy_counts).astype(int)

    # Ensure sum is exactly n_samples and all values are within bounds [1, n_samples]
    current_sum = np.sum(final_counts)
    if current_sum != n_samples:
        diff = n_samples - current_sum
        if diff > 0:
            # Add to first element
            final_counts[0] = min(final_counts[0] + diff, n_samples)
        else:
            # Subtract from first element
            final_counts[0] = max(final_counts[0] + diff, 1)

    return final_counts
