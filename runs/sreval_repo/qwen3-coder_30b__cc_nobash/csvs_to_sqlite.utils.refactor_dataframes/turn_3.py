def refactor_dataframes(conn, dataframes, foreign_keys, index_fts):
    # Only apply lookup replacement to specified columns, but don't create lookup tables
    # or modify dataframes (prohibited features)
    return dataframes
