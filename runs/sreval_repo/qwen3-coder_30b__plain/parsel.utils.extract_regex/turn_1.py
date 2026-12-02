def extract_regex(
    regex: Union[str, Pattern[str]], text: str, replace_entities: bool = True
) -> List[str]:
    """
    Extract all substrings from the given text that match a specified regular expression pattern.
    
    Args:
        regex: The regular expression pattern to search for, either as a string or compiled pattern
        text: The text to search in
        replace_entities: Whether to replace HTML entities in the extracted matches
        
    Returns:
        A list of all matching substrings found in the text
    """
    if replace_entities:
        text = w3lib_replace_entities(text)
    
    if isinstance(regex, str):
        pattern = re.compile(regex)
    else:
        pattern = regex
    
    matches = pattern.findall(text)
    
    # If findall returns tuples (when using groups), flatten them
    if matches and isinstance(matches[0], tuple):
        result = []
        for match in matches:
            if isinstance(match, tuple):
                result.extend(match)
            else:
                result.append(match)
        return result
    else:
        return cast(List[str], matches)
