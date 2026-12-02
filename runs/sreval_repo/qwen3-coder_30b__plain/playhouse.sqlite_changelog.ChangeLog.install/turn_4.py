def install(self, model, skip_fields=None, drop=True, insert=True,
            update=True, delete=True, create_table=True):
    """
    Install a change log mechanism for a given database model to track 
    insert, update, and delete operations.
    
    :param model: The Peewee model class to track changes for
    :param skip_fields: List of field names to exclude from tracking
    :param drop: Whether to drop existing triggers before creating new ones
    :param insert: Whether to create trigger for INSERT operations
    :param update: Whether to create trigger for UPDATE operations
    :param delete: Whether to create trigger for DELETE operations
    :param create_table: Whether to create the changelog table if it doesn't exist
    """
    # Create the changelog table if needed
    if create_table:
        self.model.create_table(safe=True)
    
    # Drop existing triggers if requested
    if drop:
        for action in self._actions:
            sql = self.drop_trigger_sql(model, action)
            self.db.execute_sql(sql)
    
    # Create new triggers for specified actions
    actions_to_create = []
    if insert:
        actions_to_create.append('INSERT')
    if update:
        actions_to_create.append('UPDATE')
    if delete:
        actions_to_create.append('DELETE')
    
    for action in actions_to_create:
        sql = self.trigger_sql(model, action, skip_fields)
        self.db.execute_sql(sql)
