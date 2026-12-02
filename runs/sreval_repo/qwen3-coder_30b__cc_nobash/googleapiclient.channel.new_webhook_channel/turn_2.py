@util.positional(2)
def new_webhook_channel(url, token=None, expiration=None, params=None):
    return Channel(
        "web_hook",
        str(uuid.uuid4()),
        None,
        url,
        expiration=0,
        params=params,
    )
