def fixed2csv(f, schema, output=None, skip_lines=0, encoding=None, **kwargs):
    """
    Convert a fixed-width file to a CSV file using a schema that describes the columns.

    Args:
        f: Input fixed-width file
        schema: Schema file describing the columns
        output: Output CSV file (optional, defaults to stdout)
        skip_lines: Number of lines to skip at the beginning of the input file
        encoding: Character encoding of the input file (optional)
        **kwargs: Additional arguments passed to csv.writer
    """
    # Create a FixedWidthReader with the input file and schema
    reader = FixedWidthReader(f, schema, encoding=encoding)

    # Skip specified number of lines if needed
    for i in range(skip_lines):
        next(reader)

    streaming = bool(output)

    if not streaming:
        output = StringIO()

    writer = agate.csv.writer(output)
    writer.writerows(reader)

    if not streaming:
        data = output.getvalue()
        output.close()
        return data

    # Return None when streaming
    return None
