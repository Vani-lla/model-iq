def __str__(self):
    if self.step_desc:
        step_desc = self.step_desc
    else:
        if self.num_steps:
            step_desc = 'Step %d of %d' % (self.step_num + 1, self.num_steps)
        else:
            step_desc = 'Step %d' % (self.step_num + 1)
    
    if self.reason:
        return '%s failed: %s' % (step_desc, self.reason)
    else:
        return '%s failed' % step_desc
