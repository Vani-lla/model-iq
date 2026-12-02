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
        # Only replace if it's completely empty or only contains conversion/format spec
        # but not a named argument (contains letters, numbers, underscores, etc.)
        if inner == '' or (inner.startswith(':') or inner.startswith('!') or inner.startswith('.') or inner.startswith('[')):
            # This is an anonymous positional argument - replace with numbered one
            ret += '{%s%s' % (max_anon, group[1:])
            max_anon += 1
        else:
            # This is a named/numbered argument - keep as is
            ret += group
    ret += fstr[prev_end:]
    return ret
