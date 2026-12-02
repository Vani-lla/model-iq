def refactor_dataframes(conn, dataframes, foreign_keys, index_fts):
    lookup_tables = {}
    for column, (table_name, value_column) in foreign_keys.items():
        # Now apply this to the dataframes
        for dataframe in dataframes:
            if column in dataframe.columns:
                lookup_table = lookup_tables.get(table_name)
                if lookup_table is None:
                    lookup_table = LookupTable(
                        conn=conn,
                        table_name=table_name,
                        value_column=value_column,
                        index_fts=index_fts,
                    )
                    lookup_tables[table_name] = lookup_table
                dataframe[column] = dataframe[column].apply(lookup_table.id_for_value)
    return dataframes
