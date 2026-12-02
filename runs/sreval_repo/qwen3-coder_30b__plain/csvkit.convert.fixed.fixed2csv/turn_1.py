def fixed2csv(f, schema, output=None, skip_lines=0, **kwargs):
    """
    Convert a fixed-width file to a CSV file using a schema that describes the columns.
    
    Args:
        f: Input file-like object or filename
        schema: List of tuples describing column widths and names
               e.g., [(5, 'id'), (10, 'name'), (8, 'amount')]
        output: Output file-like object or filename (optional)
        skip_lines: Number of header lines to skip (default: 0)
        **kwargs: Additional arguments to pass to agate.Table.from_csv
    
    Returns:
        agate.Table object if no output specified, otherwise None
    """
    # Create a table from the fixed-width file
    table = agate.Table.from_fixed_width(f, schema, skip_lines=skip_lines, **kwargs)
    
    # If output is specified, write to CSV
    if output is not None:
        table.to_csv(output, **kwargs)
        return None
    else:
        # Return the table object
        return table
