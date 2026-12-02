def infer_positional_format_args(fstr):
    """
    Convert format strings containing anonymous positional arguments into
    format strings with explicitly numbered positional arguments.

    For example:
        "{0} {1} {2}" -> "{0} {1} {2}" (already explicit)
        "{} {} {}" -> "{0} {1} {2}" (anonymous to explicit)
        "{0} {} {2}" -> "{0} {1} {2}" (mixed, convert anonymous)
    """
    # Track the position of anonymous arguments
    anon_count = 0
    result = []
    i = 0

    while i < len(fstr):
        # Check for escaped braces first
        if i < len(fstr) - 1 and fstr[i:i+2] == '{{':
            result.append('{{')
            i += 2
        elif i < len(fstr) - 1 and fstr[i:i+2] == '}}':
            result.append('}}')
            i += 2
        # Check for anonymous positional argument
        elif i < len(fstr) and fstr[i] == '{':
            # Look ahead to see if this is an anonymous positional arg
            # An anonymous positional arg is just '{' followed by '}'
            if i + 1 < len(fstr) and fstr[i+1] == '}':
                result.append('{' + str(anon_count) + '}')
                anon_count += 1
                i += 2
            else:
                # This is a regular format field, not anonymous
                result.append('{')
                i += 1
        else:
            result.append(fstr[i])
            i += 1

    return ''.join(result)
