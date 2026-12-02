def __str__(self):
    if self.step_desc:
        step_desc = self.step_desc
    else:
        if self.step_num is not None:
            # 1-index step numbers
            if self.last_step_num is not None and self.last_step_num != self.step_num:
                step_desc = 'Steps %d-%d' % (
                    self.step_num + 1, self.last_step_num + 1)
            else:
                step_desc = 'Step %d' % (self.step_num + 1)
        else:
            step_desc = 'Step'

    # Append 'of Z' when total number of steps is available
    if self.num_steps is not None and self.step_num is not None:
        if self.last_step_num is not None and self.last_step_num != self.step_num:
            step_desc = '%s of %d' % (step_desc, self.num_steps)
        else:
            step_desc = '%s of %d' % (step_desc, self.num_steps)

    if self.reason:
        return '%s failed: %s' % (step_desc, self.reason)
    else:
        return '%s failed' % step_desc
