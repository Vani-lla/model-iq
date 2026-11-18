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
        if match and match.group(3):
            params = match.group(3).split('&')
            return {param.split('=')[0]: param.split('=')[1] for param in params}
        return {}

    def get_fragment(self):
        match = re.match(r'^(https?://[^#]*)(#(.*))?', self.url)
        if match and match.group(3):
            return match.group(3)
        return None

# Test cases
urlhandler = URLHandler("https://www.baidu.com/s?wd=aaa&rsv_spt=1#page")
print(urlhandler.get_scheme())  # Output: https
print(urlhandler.get_host())    # Output: www.baidu.com
print(urlhandler.get_path())    # Output: /s?wd=aaa&rsv_spt=1#page
print(urlhandler.get_query_params())  # Output: {'wd': 'aaa', 'rsv_spt': '1'}
print(urlhandler.get_fragment())  # Output: page