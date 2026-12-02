def _parse_mode(line: str) -> Optional[Mode]:
    result = re.match(_mode_pattern, line)
    if not result:
        return None

    d = result.groupdict()
    resolution_width = int(d["resolution_width"])
    resolution_height = int(d["resolution_height"])
    is_high_resolution = d["is_high_resolution"] is not None
    frequencies = []

    mode = {
        "resolution_width": resolution_width,
        "resolution_height": resolution_height,
        "is_high_resolution": is_high_resolution,
        "frequencies": frequencies,
    }

    # Parse frequencies from the rest of the line
    if d["rest"]:
        # Find all frequency entries with their indicators
        freq_entries = re.findall(r'(?P<frequency>\d+\.\d+)(?P<star>\*)?(?P<plus>\+)?', d["rest"])
        for entry in freq_entries:
            frequency = float(entry[0])
            is_current = entry[1] == '*'  # Check if star is present
            is_preferred = entry[2] == '+'  # Check if plus is present
            
            frequencies.append({
                "frequency": frequency,
                "is_current": is_current,
                "is_preferred": is_preferred
            })

    return mode
