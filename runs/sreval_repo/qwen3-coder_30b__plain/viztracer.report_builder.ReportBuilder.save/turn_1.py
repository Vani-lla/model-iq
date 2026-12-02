def save(self, output_file: Union[str, TextIO] = "result.html", file_info: bool = True) -> None:
    """
    Save the generated report to an output file specified by the user.
    
    Args:
        output_file: The output file path or file object. If it's a string,
                     the report will be saved to that file path. If it's a file
                     object, the report will be written to that file object.
        file_info: Whether to include file information in the report.
    """
    # Determine if we need to close the file later
    should_close = False
    
    # If output_file is a string, open it as a file
    if isinstance(output_file, str):
        # Create directory if it doesn't exist
        output_dir = os.path.dirname(output_file)
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)
        
        # Open the file for writing
        if output_file.endswith('.gz'):
            # For gzipped files, use gzip.open
            file_handle = gzip.open(output_file, 'wt', encoding='utf-8')
        else:
            file_handle = open(output_file, 'w', encoding='utf-8')
        should_close = True
    else:
        # If it's already a file object, use it directly
        file_handle = output_file
    
    try:
        # Determine the output format based on the file extension
        if isinstance(output_file, str):
            if output_file.endswith('.json') or output_file.endswith('.json.gz'):
                output_format = "json"
            elif output_file.endswith('.html') or output_file.endswith('.htm') or output_file.endswith('.html.gz'):
                output_format = "html"
            else:
                # Default to html if no extension is specified
                output_format = "html"
        else:
            # If it's a file object, default to json format
            output_format = "json"
        
        # Generate the report
        self.generate_report(file_handle, output_format, file_info)
        
    finally:
        # Close the file if we opened it
        if should_close:
            file_handle.close()
