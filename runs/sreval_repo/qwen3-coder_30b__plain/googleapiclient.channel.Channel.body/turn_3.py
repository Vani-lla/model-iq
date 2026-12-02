def body(self):
    result = {
        "id": self.id,
        "token": self.token,
        "type": self.type,
        "address": self.address,
    }
    
    # Add optional fields if they exist and are not None/empty
    if self.expiration is not None:
        result["expiration"] = self.expiration
    if self.params is not None and self.params:
        result["params"] = self.params
    if self.resource_id:
        result["resourceId"] = self.resource_id
    if self.resource_uri:
        result["resourceUri"] = self.resource_uri
        
    return result
