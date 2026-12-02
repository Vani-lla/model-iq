def extract_regex(regex, text, replace_entities=True):
    import re
    import html
    from typing import cast, Match

    def flatten(lst):
        result = []
        for item in lst:
            if isinstance(item, (list, tuple)):
                result.extend(flatten(item))
            else:
                result.append(item)
        return result

    def w3lib_replace_entities(text, keep=None):
        if keep is None:
            keep = []

        # First, decode all HTML entities
        decoded = html.unescape(text)

        # Then re-encode the ones we want to keep
        if 'lt' in keep:
            decoded = decoded.replace('<', '&lt;')
        if 'amp' in keep:
            decoded = decoded.replace('&', '&amp;')

        return decoded

    if isinstance(regex, str):
        regex = re.compile(regex, re.UNICODE)

    # Check if the regex has a named group called "extract"
    has_extract_group = any(group_name == 'extract' for group_name in regex.groupindex)

    # If there's an "extract" named group, we want only the values from that group
    if has_extract_group:
        # For named groups, findall returns tuples with all group matches
        # We need to extract just the "extract" group values
        extracted_values = []
        for match in regex.finditer(text):
            if 'extract' in match.groupdict():
                extracted_values.append(match.group('extract'))
        strings = extracted_values
    else:
        # No "extract" named group, check if there are capturing groups
        if regex.groups > 0 and len(regex.groupindex) < regex.groups:
            # There are numbered capturing groups, return all matching values from them
            matches = regex.findall(text)
            strings = flatten(matches)
        elif regex.groups == 0:
            # No capturing groups at all, return the entire matching strings
            matches = regex.findall(text)
            strings = matches
        else:
            # Only named groups (but not "extract"), use original behavior
            matches = regex.findall(text)
            strings = flatten(matches)

    if not replace_entities:
        return strings
    return [w3lib_replace_entities(s, keep=["lt", "amp"]) for s in strings]
