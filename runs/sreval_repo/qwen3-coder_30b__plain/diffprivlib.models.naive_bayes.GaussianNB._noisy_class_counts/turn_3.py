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
    
    # Adjust counts so they sum to exactly n_total
    current_sum = noisy_counts.sum()
    
    if current_sum != n_total:
        # Calculate the adjustment needed
        adjustment = n_total - current_sum
        
        # Distribute the adjustment among the counts
        # Simple approach: add the adjustment to the first count
        # This maintains the privacy budget as we're only adding noise to one count
        if len(noisy_counts) > 0:
            # Ensure the adjusted count stays within bounds [1, n_total]
            new_value = noisy_counts[0] + adjustment
            if 1 <= new_value <= n_total:
                noisy_counts[0] = new_value
            else:
                # If adjustment would make first count out of bounds,
                # we need a more sophisticated approach
                # For now, we'll just clip it and warn
                warnings.warn("Adjustment would make first class count out of bounds. Clipping to bounds.", 
                            PrivacyLeakWarning)
                noisy_counts[0] = np.clip(new_value, 1, n_total)
    
    return noisy_counts
