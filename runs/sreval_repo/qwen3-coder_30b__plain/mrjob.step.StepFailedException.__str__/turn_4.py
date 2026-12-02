def __str__(self):
    if self.step_desc:
        step_desc = self.step_desc
    else:
        if self.num_steps:
            if self.last_step_num is not None and self.last_step_num != self.step_num:
                # Use Steps X-Y format for range of steps
                step_desc = 'Steps %d-%d of %d' % (self.step_num + 1, self.last_step_num + 1, self.num_steps)
            else:
                # Use Step X format for single step
                step_desc = 'Step %d of %d' % (self.step_num + 1, self.num_steps)
        else:
            if self.last_step_num is not None and self.last_step_num != self.step_num:
                # Use Steps X-Y format for range of steps
                step_desc = 'Steps %d-%d' % (self.step_num + 1, self.last_step_num + 1)
            else:
                # Use Step X format for single step
                step_desc = 'Step %d' % (self.step_num + 1)
    
    if self.reason:
        return '%s failed: %s' % (step_desc, self.reason)
    else:
        return '%s failed' % step_desc
