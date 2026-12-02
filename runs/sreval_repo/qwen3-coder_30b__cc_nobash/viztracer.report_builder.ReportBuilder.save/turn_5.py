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
        self.generate_report(output_file, output_format="json", file_info=file_info)

    if isinstance(output_file, str):
        self.final_messages.append(("view_command", {"output_file": os.path.abspath(output_file)}))

    self.print_messages()
