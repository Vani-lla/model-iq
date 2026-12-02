def save(self, output_file: Union[str, TextIO] = "result.html", file_info: bool = True) -> None:
    # Determine the output format based on the file extension
    if isinstance(output_file, str):
        output_format = "html"
        if output_file.endswith(".json"):
            output_format = "json"
        elif output_file.endswith(".html"):
            output_format = "html"

        # Open the file for writing
        with open(output_file, "w", encoding="utf-8") as f:
            self.generate_report(f, output_format, file_info)
    else:
        # If it's already a file object, use it directly
        output_format = "html"
        if hasattr(output_file, 'name') and output_file.name.endswith('.json'):
            output_format = "json"
        self.generate_report(output_file, output_format, file_info)
