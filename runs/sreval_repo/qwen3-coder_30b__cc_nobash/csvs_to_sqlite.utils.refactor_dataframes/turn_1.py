def refactor_dataframes(conn, dataframes, foreign_keys, index_fts):
    """Refactor dataframes by replacing column values with lookup IDs."""
    for df in dataframes:
        for column, (table_name, value_column) in foreign_keys.items():
            if column in df.columns:
                # Create a LookupTable instance for this column
                lookup = LookupTable(conn, table_name, value_column, index_fts)

                # Replace values in the column with IDs
                df[column] = df[column].apply(lookup.id_for_value)

    return dataframes
