def body(self):
    """Return a dictionary representation of a Channel object with its main attributes.
    
    Returns:
      dict: A dictionary containing the channel's main attributes.
    """
    result = {
        "type": self.type,
        "id": self.id,
        "token": self.token,
        "address": self.address,
    }
    
    if self.expiration is not None:
        result["expiration"] = self.expiration
    
    if self.params is not None:
        result["params"] = self.params
    
    if self.resource_id:
        result["resourceId"] = self.resource_id
    
    if self.resource_uri:
        result["resourceUri"] = self.resource_uri
    
    return result
