def __str__(self):
    """Return a human-readable string representation of a StepFailedException instance."""
    if self.step_desc:
        step_desc = self.step_desc
    elif self.step_num is not None and self.num_steps is not None:
        step_desc = "Step %d of %d" % (self.step_num + 1, self.num_steps)
    else:
        step_desc = "Step"

    if self.last_step_num is not None and self.last_step_num != self.step_num:
        step_desc += "s %d-%d" % (self.step_num + 1, self.last_step_num + 1)

    if self.reason:
        return "%s failed: %s" % (step_desc, self.reason)
    else:
        return "%s failed" % step_desc
