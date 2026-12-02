def process(self, source: Any):
    if isinstance(source, bytes):
        source = source.decode('utf-8')
    if not isinstance(source, str):
        return source

    new_lines = []

    for line in source.splitlines(keepends=True):
        new_line = line
        for pattern, transform in self.re_patterns:
            m = pattern.search(new_line)
            if m:
                new_line = transform(self, m)
                break
        new_lines.append(new_line)

    return "".join(new_lines)
