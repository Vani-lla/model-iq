def description(self, step_num=0):
    result = {'type': 'streaming'}

    # Add mapper if it exists
    if self._steps['mapper'] or self._steps['mapper_cmd'] or self._steps['mapper_pre_filter']:
        result['mapper'] = self.render_mapper()

    # Add combiner if it exists
    if self._steps['combiner'] or self._steps['combiner_cmd'] or self._steps['combiner_pre_filter']:
        result['combiner'] = self.render_combiner()

    # Add reducer if it exists
    if self._steps['reducer'] or self._steps['reducer_cmd'] or self._steps['reducer_pre_filter']:
        result['reducer'] = self.render_reducer()

    # Add jobconf if it exists
    if self._steps['jobconf']:
        result['jobconf'] = self._steps['jobconf']

    return result
