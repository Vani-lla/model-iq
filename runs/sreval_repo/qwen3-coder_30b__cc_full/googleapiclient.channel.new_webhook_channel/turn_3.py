@util.positional(2)
def new_webhook_channel(url, token=None, expiration=None, params=None):
    """Create a new webhook channel that sends notifications to a specified URL.

    Args:
        url: str, The URL where notifications should be sent.
        token: str, An arbitrary string associated with the channel that
            is delivered to the target address with each event delivered
            over this channel.
        expiration: int, The time, in milliseconds from the epoch, when this
            channel will expire.
        params: dict, A dictionary of string to string, with additional parameters
            controlling delivery channel behavior.

    Returns:
        Channel, A new webhook channel configured to send notifications to the specified URL.
    """
    return Channel(
        type="web_hook",
        id=str(uuid.uuid4()),
        token=token,
        address=url,
        expiration=expiration,
        params=params,
    )
