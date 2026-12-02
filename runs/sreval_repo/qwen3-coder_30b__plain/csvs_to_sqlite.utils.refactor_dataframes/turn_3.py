def refactor_dataframes(conn, dataframes, foreign_keys, index_fts):
    # Create lookup tables for each table in the dataframes
    for table_name, df in dataframes.items():
        # Get all columns from the dataframe
        columns = df.columns.tolist()
        
        # For each column that needs a lookup table (foreign key), create it
        for col in columns:
            # Check if this column is referenced in foreign_keys
            if any(fk['column'] == col for fk in foreign_keys if fk['table'] == table_name):
                # Create lookup table for this column
                value_column = col
                lookup_table = LookupTable(conn, table_name, value_column, index_fts)
                
                # Populate the lookup table with values from the dataframe
                unique_values = df[col].dropna().unique()
                for value in unique_values:
                    lookup_table.id_for_value(value)
    
    return dataframes
