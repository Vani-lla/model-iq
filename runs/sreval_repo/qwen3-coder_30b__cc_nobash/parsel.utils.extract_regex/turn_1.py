def extract_regex(
    regex: Union[str, Pattern[str]], text: str, replace_entities: bool = True
) -> List[str]:
    """Extract all substrings from the given text that match a specified regular expression pattern."""
    if replace_entities:
        text = w3lib_replace_entities(text)

    if isinstance(regex, str):
        regex = re.compile(regex)

    return regex.findall(text)
