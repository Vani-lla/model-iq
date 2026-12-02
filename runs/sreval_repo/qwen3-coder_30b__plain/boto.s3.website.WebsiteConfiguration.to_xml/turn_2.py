def to_xml(self):
    parts = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<WebsiteConfiguration xmlns="http://s3.amazonaws.com/doc/2006-03-01/">']
    
    if self.suffix is not None:
        parts.append(tag('Suffix', self.suffix))
    
    if self.error_key is not None:
        parts.append(tag('ErrorDocument', tag('Key', self.error_key)))
    
    if self.redirect_all_requests_to is not None:
        # Assuming RedirectLocation has a to_xml method
        parts.append(tag('RedirectAllRequestsTo', self.redirect_all_requests_to.to_xml()))
    
    if self.routing_rules is not None and len(self.routing_rules) > 0:
        parts.append(tag('RoutingRules', self.routing_rules.to_xml()))
    
    parts.append('</WebsiteConfiguration>')
    return ''.join(parts)
