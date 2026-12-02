def fixed2csv(f, schema, output=None, skip_lines=0, encoding=None, **kwargs):
    streaming = bool(output)

    if not streaming:
        output = StringIO()

    if isinstance(skip_lines, int):
        while skip_lines > 0:
            f.readline()
            skip_lines -= 1
    else:
        raise ValueError('skip_lines argument must be an int')

    writer = agate.csv.writer(output)
    reader = FixedWidthReader(f, schema, encoding=encoding)
    writer.writerows(reader)

    if not streaming:
        data = output.getvalue()
        output.close()
        return data

    # Return empty string when streaming
    return ''
