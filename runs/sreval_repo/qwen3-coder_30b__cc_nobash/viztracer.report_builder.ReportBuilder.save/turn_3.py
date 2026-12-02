def save(self, output_file: Union[str, TextIO] = "result.html", file_info: bool = True) -> None:
    if isinstance(output_file, str):
        # For string paths, just generate report to a default format without format detection
        with open(output_file, "w", encoding="utf-8") as f:
            self.generate_report(f, output_format="json", file_info=file_info)
    else:
        # For file-like objects, generate the report directly to them
        self.generate_report(output_file, output_format="json", file_info=file_info)
