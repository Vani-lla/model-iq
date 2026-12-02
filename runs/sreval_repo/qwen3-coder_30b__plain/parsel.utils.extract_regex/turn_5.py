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

    # Only implement: If the regular expression contains no capturing groups, return the entire matching strings
    if regex.groups == 0:
        # No capturing groups - return entire matching strings
        strings = regex.findall(text)
    else:
        # Has capturing groups - do not implement the complex logic from original
        strings = []

    strings = flatten(strings)
    if not replace_entities:
        return strings
    return [w3lib_replace_entities(s, keep=["lt", "amp"]) for s in strings]
