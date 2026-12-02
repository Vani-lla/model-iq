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

    # Use findall to get all matches
    matches = regex.findall(text)
    
    # Check if the regex has a named group called "extract"
    if regex.groupindex.get("extract") is not None:
        # Extract only the values from the "extract" group
        extracted_matches = []
        for match in regex.finditer(text):
            if "extract" in match.groupdict():
                extracted_matches.append(match.group("extract"))
        strings = extracted_matches
    else:
        # Flatten the results
        strings = flatten(matches)
    
    if not replace_entities:
        return strings
    return [w3lib_replace_entities(s, keep=["lt", "amp"]) for s in strings]
