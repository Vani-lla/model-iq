def install(self, model, skip_fields=None, drop=True, insert=True,
            update=True, delete=True, create_table=True):
    # Create the changelog table if requested
    if create_table:
        self.model.create_table(safe=True)

    # Drop existing triggers if requested
    if drop:
        for action in self._actions:
            self.db.execute_sql(self.drop_trigger_sql(model, action))

    # Install new triggers for the specified actions
    actions_to_install = []
    if insert:
        actions_to_install.append('INSERT')
    if update:
        actions_to_install.append('UPDATE')
    if delete:
        actions_to_install.append('DELETE')

    for action in actions_to_install:
        sql = self.trigger_sql(model, action, skip_fields)
        self.db.execute_sql(sql)
