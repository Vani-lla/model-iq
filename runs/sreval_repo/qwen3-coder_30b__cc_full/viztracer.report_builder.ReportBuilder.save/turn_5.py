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

        # Add view command message
        self.final_messages.append(("view_command", {"output_file": output_file}))
    else:
        # If it's already a file object, use it directly
        # Determine format from the file object's name if available
        output_format = "json"
        if hasattr(output_file, 'name') and output_file.name.endswith('.html'):
            output_format = "html"
        self.generate_report(output_file, output_format=output_format, file_info=file_info)

        # Add view command message if it's a file path
        if hasattr(output_file, 'name'):
            self.final_messages.append(("view_command", {"output_file": output_file.name}))

    # Print all accumulated messages after saving
    self.print_messages()
