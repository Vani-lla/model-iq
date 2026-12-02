@util.positional(2)
def new_webhook_channel(url, token=None, expiration=None, params=None):
    # If no expiration is provided, set it to 24 hours from now
    if expiration is None:
        # Calculate expiration time (24 hours from now) in milliseconds since epoch
        expiration_time = datetime.datetime.utcnow() + datetime.timedelta(hours=24)
        expiration = int((expiration_time - EPOCH).total_seconds() * 1000)
    
    return Channel(
        "web_hook",
        str(uuid.uuid4()),
        token,
        url,
        expiration=expiration,
        params=params,
    )
