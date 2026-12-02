def parse_tweets(raw_tweets, source, now=None):
    """Parse a list of raw tweet lines into Tweet objects."""
    from .models import Tweet
    
    if now is None:
        now = datetime.now(timezone.utc)
    
    tweets = []
    for line in raw_tweets:
        if not line.strip():
            continue
            
        try:
            # Split the line into timestamp and content
            # Assuming format: "timestamp: content" or "timestamp content"
            parts = line.strip().split(':', 1)
            if len(parts) == 2:
                timestamp_str, content = parts
            else:
                # If no colon, assume first part is timestamp
                timestamp_str = parts[0]
                content = line.strip()[len(timestamp_str):].lstrip()
                
            # Parse the timestamp
            timestamp = parse_iso8601(timestamp_str.strip())
            
            # Create Tweet object
            tweet = Tweet(
                text=content.strip(),
                created_at=timestamp,
                source=source
            )
            tweets.append(tweet)
            
        except (ValueError, IndexError) as e:
            logger.warning(f"Skipping invalid tweet line: {line}")
            continue
            
    return tweets
