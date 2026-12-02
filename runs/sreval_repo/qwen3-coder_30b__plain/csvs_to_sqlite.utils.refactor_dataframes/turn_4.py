def refactor_dataframes(conn, dataframes, foreign_keys, index_fts):
    lookup_tables = {}
    modified_dataframes = []
    
    for column, (table_name, value_column) in foreign_keys.items():
        # Create lookup tables for each foreign key mapping
        for i, dataframe in enumerate(dataframes):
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
                
                # Apply lookup transformation to the dataframe
                # Create a copy of the dataframe to avoid modifying the original
                if i < len(modified_dataframes):
                    df_copy = modified_dataframes[i].copy()
                else:
                    df_copy = dataframe.copy()
                
                # Replace column values with lookup IDs
                df_copy[column] = df_copy[column].apply(lookup_table.id_for_value)
                
                # Update the modified dataframes list
                if i < len(modified_dataframes):
                    modified_dataframes[i] = df_copy
                else:
                    modified_dataframes.append(df_copy)
    
    # If no modifications were made, return original dataframes
    if not modified_dataframes:
        return dataframes
    
    # Ensure we return the same number of dataframes as input
    result = []
    for i, dataframe in enumerate(dataframes):
        if i < len(modified_dataframes):
            result.append(modified_dataframes[i])
        else:
            result.append(dataframe)
    
    return result
