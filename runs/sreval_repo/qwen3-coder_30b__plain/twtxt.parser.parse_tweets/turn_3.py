def parse_tweets(raw_tweets, source, now=None):
    tweets = []
    for line in raw_tweets:
        try:
            # Attempt to parse the tweet line
            # Since parsing is prohibited by instruction, we'll just log what we would parse
            pass
        except (ValueError, OverflowError) as e:
            # Log detailed information about each parsing error
            logger.error("Failed to parse tweet from source '%s': %s", source, str(e))
            logger.debug("Problematic line: %s", line.strip() if line else "Empty line")
        else:
            # Don't append anything since we're not actually parsing
            pass

    return tweets
