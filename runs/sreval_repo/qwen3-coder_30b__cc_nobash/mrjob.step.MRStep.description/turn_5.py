def description(self, step_num=0):
    desc = {'type': 'streaming'}

    # Include mapper if it's the first step OR if there's an explicit mapper or combiner
    if (step_num == 0 or 
        self._steps['mapper'] is not None or 
        self._steps['combiner'] is not None):
        desc['mapper'] = self.render_mapper()

    if self._steps['combiner'] is not None:
        desc['combiner'] = self.render_combiner()
    if self._steps['reducer'] is not None:
        desc['reducer'] = self.render_reducer()

    # Include input_manifest: True if mapper_raw is set
    if self._steps['mapper_raw'] is not None:
        desc['input_manifest'] = True

    # Include jobconf if it's set
    if self._steps['jobconf']:
        desc['jobconf'] = self._steps['jobconf']

    return desc
