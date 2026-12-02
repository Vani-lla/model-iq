def description(self, step_num=0):
    """Return a dictionary describing this MRStep instance."""
    # Start with the basic structure
    desc = {'type': 'streaming'}
    
    # Add mapper if it exists
    if self._steps['mapper'] or self.has_explicit_mapper:
        desc['mapper'] = self.render_mapper()
    
    # Add combiner if it exists
    if self._steps['combiner'] or self.has_explicit_combiner:
        desc['combiner'] = self.render_combiner()
    
    # Add reducer if it exists
    if self._steps['reducer'] or self.has_explicit_reducer:
        desc['reducer'] = self.render_reducer()
    
    # Add jobconf if it exists
    if self._steps['jobconf']:
        desc['jobconf'] = self._steps['jobconf']
    
    return desc
