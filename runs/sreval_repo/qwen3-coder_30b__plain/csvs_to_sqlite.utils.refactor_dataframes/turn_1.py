def refactor_dataframes(conn, dataframes, foreign_keys, index_fts):
    """
    Refactor specified columns in a list of pandas dataframes by replacing 
    their values with corresponding lookup IDs from database tables.
    
    Args:
        conn: SQLite database connection
        dataframes: List of pandas DataFrames to refactor
        foreign_keys: List of dictionaries specifying which columns to refactor
                     and their corresponding lookup table names
        index_fts: Boolean indicating whether to create FTS indexes
    
    Returns:
        List of refactored pandas DataFrames
    """
    # Create lookup tables for each foreign key
    lookup_tables = {}
    for fk in foreign_keys:
        table_name = fk["table"]
        value_column = fk["column"]
        if table_name not in lookup_tables:
            lookup_tables[table_name] = LookupTable(
                conn, table_name, value_column, index_fts
            )
    
    # Refactor each dataframe
    refactored_dataframes = []
    for df in dataframes:
        refactored_df = df.copy()
        
        # Apply refactoring for each foreign key
        for fk in foreign_keys:
            table_name = fk["table"]
            value_column = fk["column"]
            lookup_table = lookup_tables[table_name]
            
            # Replace values with IDs
            if value_column in refactored_df.columns:
                refactored_df[value_column] = refactored_df[value_column].apply(
                    lambda x: lookup_table.id_for_value(x)
                )
        
        refactored_dataframes.append(refactored_df)
    
    return refactored_dataframes
