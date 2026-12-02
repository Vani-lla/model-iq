def extract_regex(
    regex: Union[str, Pattern[str]], text: str, replace_entities: bool = True
) -> List[str]:
    """Extract all substrings from the given text that match a specified regular expression pattern.

    Args:
        regex: The regular expression pattern to match
        text: The text to search in
        replace_entities: Whether to replace HTML entities in the text

    Returns:
        A list of all matching substrings
    """
    if replace_entities:
        text = w3lib_replace_entities(text)

    if isinstance(regex, str):
        regex = re.compile(regex)

    return regex.findall(text)
