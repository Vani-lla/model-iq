def fixed2csv(f, schema, output=None, skip_lines=0, **kwargs):
    if output is None:
        # Return as string
        output_buffer = StringIO()
        writer = agate.csv.writer(output_buffer)
        reader = FixedWidthReader(f, schema)
        writer.writerows(reader)
        
        data = output_buffer.getvalue()
        output_buffer.close()
        
        return data
    else:
        # Write to file
        with open(output, 'w', newline='', encoding='utf-8') as output_file:
            writer = agate.csv.writer(output_file)
            reader = FixedWidthReader(f, schema)
            writer.writerows(reader)
        
        return None
