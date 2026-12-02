def process(self, source: Any):
    if not isinstance(source, str):
        if isinstance(source, bytes):
            source = source.decode('utf-8')
        else:
            return source

    new_lines = []

    for line in source.splitlines():
        for pattern, transform in self.re_patterns:
            m = pattern.match(line)
            if m:
                new_lines.append(transform(self, m))
                break
        else:
            new_lines.append(line)

    return "\n".join(new_lines)
