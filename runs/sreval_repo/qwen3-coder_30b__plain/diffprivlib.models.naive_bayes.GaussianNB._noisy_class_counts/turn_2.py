def _noisy_class_counts(self, y, random_state):
    unique_y = np.unique(y)
    n_total = y.shape[0]

    # Add random noise to each class count using truncated geometric mechanism
    noisy_counts = np.zeros(len(unique_y), dtype=int)
    
    for i, y_i in enumerate(unique_y):
        # Calculate the actual count for this class
        actual_count = (y == y_i).sum()
        
        # Use truncated geometric mechanism with sensitivity 1
        # Lower bound = 1, Upper bound = n_total, Privacy budget = epsilon/3
        mech = GeometricTruncated(epsilon=self.epsilon / 3, lower=1, upper=n_total, random_state=random_state)
        noisy_counts[i] = mech.randomise(actual_count)
    
    return noisy_counts
