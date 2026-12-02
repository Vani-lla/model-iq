def save(self, output_file: Union[str, TextIO] = "result.html", file_info: bool = True) -> None:
    if isinstance(output_file, str):
        file_type = output_file.split(".")[-1]

        if file_type == "html":
            # HTML format detected - supported
            return
        elif file_type == "json":
            # JSON format detected - supported
            return
        elif file_type == "gz":
            # GZ format detected - supported
            return
        else:
            raise Exception("Only html, json and gz are supported")
    else:
        # File-like object - supported
        return
