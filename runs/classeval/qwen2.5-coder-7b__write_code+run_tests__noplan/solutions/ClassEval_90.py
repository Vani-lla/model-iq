import urllib.parse

class URLHandler:
    def __init__(self, url):
        self.url = url

    def get_scheme(self):
        return urllib.parse.urlparse(self.url).scheme

    def get_host(self):
        return urllib.parse.urlparse(self.url).netloc

    def get_path(self):
        return urllib.parse.urlparse(self.url).path

    def get_query_params(self):
        return urllib.parse.parse_qs(urllib.parse.urlparse(self.url).query)

    def get_fragment(self):
        return urllib.parse.urlparse(self.url).fragment