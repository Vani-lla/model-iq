def parse_tweets(raw_tweets, source, now=None):
    """Parse a list of raw tweet lines into Tweet objects."""
    from twtxt.models import Tweet

    if now is None:
        now = datetime.now(timezone.utc)

    tweets = []
    for raw_tweet in raw_tweets:
        try:
            tweet = parse_tweet(raw_tweet, source, now)
            tweets.append(tweet)
        except (ValueError, TypeError) as e:
            if source.url:
                logger.debug("Skipping invalid tweet from {}: {}".format(source.url, e))
            else:
                logger.debug("Skipping invalid tweet: {}".format(e))
            continue

    return tweets
