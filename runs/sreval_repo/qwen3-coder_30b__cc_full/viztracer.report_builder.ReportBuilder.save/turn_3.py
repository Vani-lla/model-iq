def save(self, output_file: Union[str, TextIO] = "result.html", file_info: bool = True) -> None:
    if isinstance(output_file, str):
        file_type = output_file.split(".")[-1]

        if file_type == "html":
            with open(output_file, "w", encoding="utf-8") as f:
                self.generate_report(f, output_format="html", file_info=file_info)
        elif file_type == "json":
            with open(output_file, "w", encoding="utf-8") as f:
                self.generate_report(f, output_format="json", file_info=file_info)
        elif file_type == "gz":
            with gzip.open(output_file, "wt") as f:
                self.generate_report(f, output_format="json", file_info=file_info)
        else:
            raise Exception("Only html, json and gz are supported")
    else:
        # If it's already a file object, use it directly
        # Determine format from the file object's name if available
        output_format = "json"
        if hasattr(output_file, 'name') and output_file.name.endswith('.html'):
            output_format = "html"
        self.generate_report(output_file, output_format=output_format, file_info=file_info)
