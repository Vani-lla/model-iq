@util.positional(2)
def new_webhook_channel(url, token=None, expiration=None, params=None):
    """Create a new webhook channel that sends notifications to a specified URL.

    Args:
        url: str, The URL where notifications should be sent.
        token: str, An arbitrary string associated with the channel that
            is delivered to the target address with each event delivered
            over this channel.
        expiration: datetime, The time when this channel will expire. If a datetime
            object is provided, it will be converted to milliseconds since the Unix epoch.
            If the expiration time is in the past, it will be set to zero.
        params: dict, A dictionary of string to string, with additional parameters
            controlling delivery channel behavior.

    Returns:
        Channel, A new webhook channel object.
    """
    # Convert expiration time to milliseconds since Unix epoch if it's a datetime object
    expiration_ms = None
    if expiration is not None:
        if hasattr(expiration, 'timestamp'):
            # It's a datetime object, convert to milliseconds since epoch
            expiration_ms = int(expiration.timestamp() * 1000)
            # If expiration is in the past, set to zero
            if expiration_ms < 0:
                expiration_ms = 0
        else:
            # Assume it's already in milliseconds
            expiration_ms = expiration

    return Channel(
        type="web_hook",
        id=str(uuid.uuid4()),
        token=token,
        address=url,
        expiration=expiration_ms,
        params=params,
    )
