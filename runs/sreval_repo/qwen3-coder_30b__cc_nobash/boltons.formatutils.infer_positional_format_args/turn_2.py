def infer_positional_format_args(fstr):
    import re
    _pos_farg_re = re.compile(r'\{\{|\}\}|\{[^}]*\}')
    ret, max_anon = '', 0
    # look for {: or {! or {. or {[ or {}
    start, end, prev_end = 0, 0, 0
    for match in _pos_farg_re.finditer(fstr):
        start, end, group = match.start(), match.end(), match.group()
        if prev_end < start:
            ret += fstr[prev_end:start]
        prev_end = end
        if group == '{{' or group == '}}':
            ret += group
            continue
        # Check if it's an anonymous positional argument
        inner = group[1:-1]  # Remove { and }
        # If inner is empty, this is an anonymous positional arg like {}
        if inner == '':
            ret += '{%s}' % (max_anon)
            max_anon += 1
        # If inner starts with a digit, it's already numbered
        elif inner[0].isdigit():
            ret += group
        # If inner starts with conversion (!), format spec (:), attribute access (.), or index ([)
        elif inner.startswith('!') or inner.startswith(':') or inner.startswith('.') or inner.startswith('['):
            # This is a field with spec/conversion but no explicit number - treat as anonymous
            ret += '{%s%s' % (max_anon, group[1:])
            max_anon += 1
        else:
            # This is a named argument like {name}
            ret += group
    ret += fstr[prev_end:]
    return ret
