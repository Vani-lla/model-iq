def install(self, model, skip_fields=None, drop=True, insert=True,
            update=True, delete=True, create_table=True):
    # Create the changelog table if requested
    if create_table:
        self.model.create_table(safe=True)

    # Drop existing triggers if requested
    if drop:
        for action in self._actions:
            if action == 'INSERT' and not insert:
                continue
            elif action == 'UPDATE' and not update:
                continue
            elif action == 'DELETE' and not delete:
                continue

            sql = self.drop_trigger_sql(model, action)
            self.db.execute_sql(sql)

    # Install new triggers
    for action in self._actions:
        if action == 'INSERT' and not insert:
            continue
        elif action == 'UPDATE' and not update:
            continue
        elif action == 'DELETE' and not delete:
            continue

        sql = self.trigger_sql(model, action, skip_fields)
        self.db.execute_sql(sql)
