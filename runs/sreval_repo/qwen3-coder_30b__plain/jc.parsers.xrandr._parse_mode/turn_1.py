def _parse_mode(line: str) -> Optional[Mode]:
    result = re.match(_mode_pattern, line)
    if not result:
        return None

    matches = result.groupdict()
    mode: Mode = {
        "resolution_width": int(matches["resolution_width"]),
        "resolution_height": int(matches["resolution_height"]),
        "is_high_resolution": matches["is_high_resolution"] == "i",
        "frequencies": []
    }

    frequencies_line = matches["rest"]
    freq_results = re.findall(_frequencies_pattern, frequencies_line)
    
    for freq_result in freq_results:
        frequency = float(freq_result[0])
        is_current = freq_result[2] == "*"
        is_preferred = freq_result[2] == "+"
        
        mode["frequencies"].append({
            "frequency": frequency,
            "is_current": is_current,
            "is_preferred": is_preferred
        })

    return mode
