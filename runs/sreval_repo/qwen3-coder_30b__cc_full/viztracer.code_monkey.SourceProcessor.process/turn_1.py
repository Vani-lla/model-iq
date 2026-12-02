def process(self, source: Any):
    if isinstance(source, str):
        lines = source.splitlines(keepends=True)
    else:
        lines = source

    new_lines = []
    for line in lines:
        processed_line = line
        for pattern, transform_func in self.re_patterns:
            match = pattern.search(processed_line)
            if match:
                processed_line = transform_func(self, match)
                break
        new_lines.append(processed_line)

    return "".join(new_lines)
