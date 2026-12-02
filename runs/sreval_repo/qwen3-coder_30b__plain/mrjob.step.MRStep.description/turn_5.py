def description(self, step_num=0):
    desc = {'type': 'streaming'}
    
    # Add mapper key if it's the first step OR if there's an explicit mapper or combiner
    if (step_num == 0 or 
        self.has_explicit_mapper or 
        self.has_explicit_combiner):
        desc['mapper'] = self.render_mapper()
    
    # Add combiner key if there's an explicit combiner
    if self.has_explicit_combiner:
        desc['combiner'] = self.render_combiner()
    
    # Add reducer key if there's an explicit reducer
    if self.has_explicit_reducer:
        desc['reducer'] = self.render_reducer()
    
    # Include input_manifest if mapper_raw is set
    if self._steps.get('mapper_raw'):
        desc['input_manifest'] = True
    
    # Include jobconf if it's set
    if self._steps.get('jobconf'):
        desc['jobconf'] = self._steps['jobconf']
    
    return desc
