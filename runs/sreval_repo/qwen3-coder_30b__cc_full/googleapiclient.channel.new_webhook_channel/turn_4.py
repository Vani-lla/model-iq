@util.positional(2)
def new_webhook_channel(url, token=None, expiration=None, params=None):
    """Create a new webhook channel that sends notifications to a specified URL.

    Args:
        url: str, The URL where notifications should be sent.
        token: str, An arbitrary string associated with the channel that
            is delivered to the target address with each event delivered
            over this channel.
        expiration: datetime.datetime or int, The time when this channel will expire.
            If a datetime object is provided, it will be converted to milliseconds 
            since the Unix epoch. If the expiration time is in the past, it will 
            be set to zero.
        params: dict, A dictionary of string to string, with additional parameters
            controlling delivery channel behavior.

    Returns:
        Channel, A new webhook channel configured to send notifications to the specified URL.
    """
    # Convert datetime object to milliseconds since Unix epoch
    if expiration is not None:
        if isinstance(expiration, datetime.datetime):
            # Calculate milliseconds since epoch
            expiration = int((expiration - EPOCH).total_seconds() * 1000)
        # If expiration time is in the past, set it to zero
        if expiration < 0:
            expiration = 0

    return Channel(
        type="web_hook",
        id=str(uuid.uuid4()),
        token=token,
        address=url,
        expiration=expiration,
        params=params,
    )
