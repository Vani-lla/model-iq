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

    # Check if there are any capturing groups
    if regex.groups == 0:
        # No capturing groups - return entire matching strings
        matches = regex.findall(text)
        strings = matches if isinstance(matches, list) else [matches]
    elif "extract" in regex.groupindex:
        # named group
        try:
            extracted = cast(Match[str], regex.search(text)).group("extract")
        except AttributeError:
            strings = []
        else:
            strings = [extracted] if extracted is not None else []
    else:
        # Check if there are numbered capturing groups
        if regex.groups > 0:
            # Find all matches and extract values from numbered groups
            matches = regex.findall(text)
            strings = []
            if matches:
                # If findall returns tuples (multiple groups), flatten them
                if isinstance(matches[0], tuple):
                    for match in matches:
                        strings.extend(list(match))
                else:
                    # Single group matches
                    strings = matches
        else:
            # No groups at all
            strings = []

    strings = flatten(strings)
    if not replace_entities:
        return strings
    return [w3lib_replace_entities(s, keep=["lt", "amp"]) for s in strings]
