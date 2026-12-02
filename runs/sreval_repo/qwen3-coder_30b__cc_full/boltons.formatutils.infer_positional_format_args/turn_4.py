def infer_positional_format_args(fstr):
    """
    Convert format strings containing anonymous positional arguments into
    format strings with explicitly numbered positional arguments.

    For example:
    >>> infer_positional_format_args("Hello {} world")
    'Hello {0} world'
    >>> infer_positional_format_args("{} {} {}")
    '{0} {1} {2}'
    """
    # Find all anonymous positional arguments and replace them with numbered ones
    arg_count = 0
    result = []

    i = 0
    while i < len(fstr):
        if fstr[i] == '{':
            # Check if this is an escaped brace {{ (which should be preserved)
            if i + 1 < len(fstr) and fstr[i+1] == '{':
                result.append('{{')  # Preserve the escaped brace
                i += 2
                continue

            # Look for the closing brace to determine if it's anonymous
            j = i + 1
            while j < len(fstr) and fstr[j] != '}':
                j += 1

            if j < len(fstr):  # Found closing brace
                inner_content = fstr[i+1:j]

                # If the content is empty (anonymous positional arg), replace with numbered
                if not inner_content:
                    result.append('{%d}' % arg_count)
                    arg_count += 1
                else:
                    # Check if it's a numbered argument or named argument
                    # If it starts with a digit, it's already numbered
                    # If it contains a dot or bracket, it's likely a named access
                    # Otherwise, it's an anonymous positional that should be numbered
                    is_numbered = False
                    try:
                        int(inner_content)
                        is_numbered = True
                    except ValueError:
                        pass

                    if is_numbered or '.' in inner_content or '[' in inner_content:
                        # Already numbered or named access - keep as is
                        result.append('{%s}' % inner_content)
                    else:
                        # Anonymous positional argument - replace with numbered
                        result.append('{%d}' % arg_count)
                        arg_count += 1
                i = j + 1
            else:
                # Unclosed brace, treat as literal
                result.append('{')
                i += 1
        elif fstr[i] == '}':
            # Check if this is an escaped brace }}
            if i + 1 < len(fstr) and fstr[i+1] == '}':
                result.append('}}')  # Preserve the escaped brace
                i += 2
                continue
            else:
                result.append('}')
                i += 1
        else:
            result.append(fstr[i])
            i += 1

    return ''.join(result)
