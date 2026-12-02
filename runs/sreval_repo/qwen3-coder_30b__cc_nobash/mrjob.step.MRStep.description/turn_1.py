def description(self, step_num=0):
    desc = {'type': 'streaming'}

    if self._steps['mapper'] is not None:
        desc['mapper'] = self.render_mapper()
    if self._steps['combiner'] is not None:
        desc['combiner'] = self.render_combiner()
    if self._steps['reducer'] is not None:
        desc['reducer'] = self.render_reducer()

    if self._steps['jobconf']:
        desc['jobconf'] = self._steps['jobconf']

    return desc
