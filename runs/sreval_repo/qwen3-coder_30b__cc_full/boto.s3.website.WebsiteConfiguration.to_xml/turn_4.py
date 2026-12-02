def to_xml(self):
    parts = []
    if self.suffix:
        parts.append(tag('IndexDocument', tag('Suffix', self.suffix)))
    if self.error_key:
        parts.append(tag('ErrorDocument', tag('Key', self.error_key)))
    if self.redirect_all_requests_to:
        parts.append(self.redirect_all_requests_to.to_xml())
    if self.routing_rules:
        parts.append(self.routing_rules.to_xml())
    namespace = 'http://s3.amazonaws.com/doc/2006-03-01/'
    xml_content = '\n'.join(parts)
    return '<?xml version="1.0" encoding="UTF-8"?>\n<WebsiteConfiguration xmlns="%s">%s</WebsiteConfiguration>' % (namespace, xml_content)
