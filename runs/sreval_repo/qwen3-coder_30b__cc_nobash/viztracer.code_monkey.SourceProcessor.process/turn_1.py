def process(self, source: Any):
    if isinstance(source, str):
        lines = source.splitlines(keepends=True)
    else:
        lines = source

    new_lines = []
    for line in lines:
        new_line = line
        for pattern, transform in self.re_patterns:
            match = pattern.search(new_line)
            if match:
                new_line = transform(self, match)
                break
        new_lines.append(new_line)

    if isinstance(source, str):
        return "".join(new_lines)
    else:
        return new_lines
