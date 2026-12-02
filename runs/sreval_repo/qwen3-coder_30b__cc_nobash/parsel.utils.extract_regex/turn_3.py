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
        # Check if there are any capturing groups (numbered)
        if regex.groups > 0:
            # Find all matches and flatten the groups into a single list
            all_groups = []
            for match in regex.finditer(text):
                # match.groups() returns all captured groups as a tuple
                # We want to flatten this into a single list
                all_groups.extend(match.groups())
            return all_groups
        else:
            # No capturing groups, return all matches
            return regex.findall(text)
