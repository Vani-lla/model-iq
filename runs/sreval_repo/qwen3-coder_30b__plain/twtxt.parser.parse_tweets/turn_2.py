def parse_tweets(raw_tweets, source, now=None):
    tweets = []
    for line in raw_tweets:
        try:
            tweet = parse_tweet(line, source, now)
        except (ValueError, OverflowError) as e:
            logger.warning(f"Skipping malformed tweet: {line.strip()}")
            logger.debug(f"Error details: {e}")
            pass
        else:
            tweets.append(tweet)

    return tweets
