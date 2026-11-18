import re

class URLHandler:
    def __init__(self, url):
        self.url = url

    def get_scheme(self):
        match = re.match(r'^(https?://)', self.url)
        if match:
            return match.group(1)
        return None

    def get_host(self):
        match = re.match(r'^(https?://)([^/]+)', self.url)
        if match:
            return match.group(2)
        return None

    def get_path(self):
        match = re.match(r'^(https?://[^/]+)(.*)', self.url)
        if match:
            return match.group(2)
        return None

    def get_query_params(self):
        match = re.match(r'^(https?://[^?#]*)(\?([^#]*))?', self.url)
        if match:
            query_string = match.group(3)
            if query_string:
                return dict(item.split('=') for item in query_string.split('&'))
        return {}

    def get_fragment(self):
        match = re.match(r'^(https?://[^#]*)(#(.*))?', self.url)
        if match:
            fragment = match.group(3)
            if fragment:
                return fragment
        return None
