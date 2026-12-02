def save(self, output_file: Union[str, TextIO] = "result.html", file_info: bool = True) -> None:
    if isinstance(output_file, str):
        file_type = output_file.split(".")[-1]

        if file_type == "html":
            # HTML format detected - supported
            pass
        elif file_type == "json":
            # JSON format detected - supported
            pass
        elif file_type == "gz":
            # GZ format detected - supported
            pass
        else:
            raise Exception("Only html, json and gz are supported")
        
        # Get absolute path for the output file
        abs_path = os.path.abspath(output_file)
        
        # Handle gzip compression
        if file_type == "gz":
            with gzip.open(output_file, "wt", encoding="utf-8") as f:
                self.generate_report(f, "json", file_info)
        else:
            with open(output_file, "w", encoding="utf-8") as f:
                self.generate_report(f, file_type, file_info)
            
        # Append message with absolute path
        self.final_messages.append(("view_command", {"output_file": abs_path}))
    else:
        # File-like object - supported
        self.generate_report(output_file, "html", file_info)  # Default to html for file objects
        # For file-like objects, we can't easily get the absolute path, so we skip appending message
        return
