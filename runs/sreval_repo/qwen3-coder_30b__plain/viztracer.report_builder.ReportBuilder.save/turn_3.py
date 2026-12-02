def save(self, output_file: Union[str, TextIO] = "result.html", file_info: bool = True) -> None:
    if isinstance(output_file, str):
        # Detect output format based on file extension
        if output_file.endswith('.html'):
            output_format = "html"
        elif output_file.endswith('.json'):
            output_format = "json"
        elif output_file.endswith('.gz'):
            # For .gz files, we need to check the inner file extension
            # If it's .json.gz, use json format; if it's .html.gz, use html format
            # Default to json for .gz files without inner extension detection
            if output_file.endswith('.json.gz'):
                output_format = "json"
            elif output_file.endswith('.html.gz'):
                output_format = "html"
            else:
                # For .gz files without specific extension, default to json
                output_format = "json"
        else:
            # Default to html for unknown extensions
            output_format = "html"
            
        with open(output_file, "w", encoding="utf-8") as f:
            self.generate_report(f, output_format=output_format, file_info=file_info)
    else:
        # For file-like objects, generate the report directly to them
        self.generate_report(output_file, output_format="json", file_info=file_info)
