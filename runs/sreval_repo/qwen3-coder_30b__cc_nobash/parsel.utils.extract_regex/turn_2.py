def extract_regex(
    regex: Union[str, Pattern[str]], text: str, replace_entities: bool = True
) -> List[str]:
    """Extract all substrings from the given text that match a specified regular expression pattern."""
    if replace_entities:
        text = w3lib_replace_entities(text)

    if isinstance(regex, str):
        regex = re.compile(regex)

    # Check if regex has a named group called "extract"
    if "extract" in regex.groupindex:
        # If it does, find all matches and extract only the "extract" group
        extracted_matches = []
        for match in regex.finditer(text):
            extracted_matches.append(match.group("extract"))
        return extracted_matches
    else:
        # Otherwise, return all matches as before
        return regex.findall(text)
