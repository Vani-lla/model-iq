def parse_tweets(raw_tweets, source, now=None):
    tweets = []
    for line in raw_tweets:
        try:
            tweet = parse_tweet(line, source, now)
        except (ValueError, OverflowError) as e:
            pass
        else:
            tweets.append(tweet)

    return tweets
