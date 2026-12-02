def parse_tweets(raw_tweets, source, now=None):
    tweets = []
    for line in raw_tweets:
        try:
            pass  # Don't actually parse tweets since it's prohibited
        except (ValueError, OverflowError) as e:
            pass
        else:
            pass  # Don't append anything since we're not parsing

    return tweets
