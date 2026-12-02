def to_xml(self):
    parts = ['<?xml version="1.0" encoding="UTF-8"?>']
    inner_parts = []
    if self.suffix:
        inner_parts.append(tag('IndexDocument', tag('Suffix', self.suffix)))
    if self.error_key:
        inner_parts.append(tag('ErrorDocument', tag('Key', self.error_key)))
    if self.redirect_all_requests_to:
        inner_parts.append(self.redirect_all_requests_to.to_xml())
    if self.routing_rules:
        inner_parts.append(self.routing_rules.to_xml())
    if inner_parts:
        parts.append('<WebsiteConfiguration xmlns="http://s3.amazonaws.com/doc/2006-03-01/">')
        parts.extend(inner_parts)
        parts.append('</WebsiteConfiguration>')
    else:
        parts.append('<WebsiteConfiguration xmlns="http://s3.amazonaws.com/doc/2006-03-01/">/>')
    return '\n'.join(parts)
