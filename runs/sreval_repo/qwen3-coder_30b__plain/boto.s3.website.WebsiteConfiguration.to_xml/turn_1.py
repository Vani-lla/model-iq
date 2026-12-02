def to_xml(self):
    """
    Convert a WebsiteConfiguration instance into an XML string representation.
    
    :returns: XML string representation of the website configuration
    :rtype: str
    """
    if self.redirect_all_requests_to is not None:
        # If redirect_all_requests_to is set, only that should be included
        xml = '<WebsiteConfiguration>'
        xml += self.redirect_all_requests_to.to_xml()
        xml += '</WebsiteConfiguration>'
        return xml
    
    # Otherwise, include suffix and error_key
    xml = '<WebsiteConfiguration>'
    
    if self.suffix:
        xml += tag('IndexDocument', tag('Suffix', self.suffix))
    
    if self.error_key:
        xml += tag('ErrorDocument', tag('Key', self.error_key))
    
    if self.routing_rules and len(self.routing_rules) > 0:
        xml += self.routing_rules.to_xml()
    
    xml += '</WebsiteConfiguration>'
    return xml
