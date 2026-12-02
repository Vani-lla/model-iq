def __str__(self):
    if self.step_num is not None and self.num_steps is not None:
        if self.last_step_num is not None and self.last_step_num != self.step_num:
            # Use 1-based indexing for display with total steps
            step_info = "Steps %d-%d of %d" % (self.step_num + 1, self.last_step_num + 1, self.num_steps)
        else:
            # Use 1-based indexing for display with total steps
            step_info = "Step %d of %d" % (self.step_num + 1, self.num_steps)
    elif self.step_desc:
        step_info = self.step_desc
    else:
        step_info = "Unknown step"

    if self.reason:
        return "%s failed: %s" % (step_info, self.reason)
    else:
        return "%s failed" % step_info
