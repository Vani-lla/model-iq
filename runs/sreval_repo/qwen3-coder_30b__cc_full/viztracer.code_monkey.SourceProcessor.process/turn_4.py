def process(self, source: Any):
    if isinstance(source, bytes):
        source = source.decode("utf-8")
    elif not isinstance(source, str):
        return source

    new_lines = []

    for line in source.splitlines(keepends=True):
        for pattern, transform in self.re_patterns:
            m = pattern.search(line)
            if m:
                new_lines.append(transform(self, m))
                break
        else:
            new_lines.append(line)

    return "".join(new_lines)
