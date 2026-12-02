def refactor_dataframes(conn, dataframes, foreign_keys, index_fts):
    # Create lookup tables for each foreign key reference using the specified value_column
    lookup_tables = {}
    for column, (table_name, value_column) in foreign_keys.items():
        if table_name not in lookup_tables:
            lookup_tables[table_name] = LookupTable(conn, table_name, value_column, index_fts)

    # Process each dataframe
    for df in dataframes:
        # For each foreign key column, replace values with IDs
        for column, (table_name, value_column) in foreign_keys.items():
            if column in df.columns:
                # Get the lookup table for this reference
                lookup_table = lookup_tables[table_name]
                # Replace values in the column with their corresponding IDs
                df[column] = df[column].apply(lookup_table.id_for_value)
