def description(self, step_num=0):
    result = {'type': 'streaming'}

    # Use a mapper if:
    #   - the user writes one
    #   - it is the first step and we don't want to mess up protocols
    #   - there are only combiners and we don't want to mess up protocols
    if (step_num == 0 or
            self.has_explicit_mapper or
            self.has_explicit_combiner):
        result['mapper'] = self.render_mapper()

    # Add combiner if it exists
    if self.has_explicit_combiner:
        result['combiner'] = self.render_combiner()

    # Add reducer if it exists
    if self._steps['reducer'] or self._steps['reducer_cmd'] or self._steps['reducer_pre_filter']:
        result['reducer'] = self.render_reducer()

    # Add jobconf if it exists
    if self._steps['jobconf']:
        result['jobconf'] = self._steps['jobconf']

    # Add input_manifest if mapper_raw is set
    if self._steps['mapper_raw']:
        result['input_manifest'] = True

    return result
