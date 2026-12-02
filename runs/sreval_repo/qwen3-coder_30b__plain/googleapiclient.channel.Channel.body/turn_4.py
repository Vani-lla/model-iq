def body(self):
    result = {}
    if self.id:
        result["id"] = self.id
    if self.token:
        result["token"] = self.token
    if self.type:
        result["type"] = self.type
    if self.address:
        result["address"] = self.address
    if self.params:
        result["params"] = self.params
    if self.resource_id:
        result["resourceId"] = self.resource_id
    if self.resource_uri:
        result["resourceUri"] = self.resource_uri
    if self.expiration is not None:
        result["expiration"] = self.expiration

    return result
