def to_xml(self):
    parts = ['<?xml version="1.0" encoding="UTF-8"?>']
    parts.append('<WebsiteConfiguration xmlns="http://s3.amazonaws.com/doc/2006-03-01/">')
    
    if self.suffix:
        parts.append(tag('Suffix', self.suffix))
    
    if self.error_key:
        parts.append(tag('ErrorDocument', tag('Key', self.error_key)))
    
    if self.redirect_all_requests_to:
        # Assuming redirect_all_requests_to has a to_xml method or similar
        parts.append(tag('RedirectAllRequestsTo', self.redirect_all_requests_to.to_xml()))
    
    if self.routing_rules:
        parts.append(self.routing_rules.to_xml())
    
    parts.append('</WebsiteConfiguration>')
    return ''.join(parts)
