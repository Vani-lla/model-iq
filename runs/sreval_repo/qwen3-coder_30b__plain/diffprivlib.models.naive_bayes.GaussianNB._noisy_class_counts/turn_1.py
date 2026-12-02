def _noisy_class_counts(self, y, random_state):
    """Compute the noisy count of each unique class label in the target array.

    Parameters
    ----------
    y : array-like, shape (n_samples,)
        Target values.

    random_state : RandomState
        Controls the randomness of the model.  To obtain a deterministic behaviour during randomisation,
        ``random_state`` has to be fixed to an integer.

    Returns
    -------
    class_counts : array-like, shape (n_classes,)
        Noisy count of each unique class label.
    """
    classes = self.classes_
    unique_y, counts = np.unique(y, return_counts=True)
    
    # Create a mapping from class labels to indices
    class_to_index = {cls: i for i, cls in enumerate(classes)}
    
    # Initialize noisy counts array
    noisy_counts = np.zeros(len(classes), dtype=np.float64)
    
    # Fill in the counts for classes that appear in y
    for cls, count in zip(unique_y, counts):
        idx = class_to_index[cls]
        noisy_counts[idx] = count
    
    # Add Laplace noise to satisfy differential privacy
    # Split epsilon between all classes
    local_epsilon = self.epsilon / len(classes)
    
    for i in range(len(classes)):
        if noisy_counts[i] > 0:
            mech = GeometricTruncated(epsilon=local_epsilon, lower=0, upper=noisy_counts[i], random_state=random_state)
            noisy_counts[i] = max(0, noisy_counts[i] + mech.randomise())
    
    return noisy_counts
