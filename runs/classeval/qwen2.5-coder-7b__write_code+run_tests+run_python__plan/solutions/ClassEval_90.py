import urllib.parse

class URLHandler:
    def __init__(self, url):
        self.parsed_url = urllib.parse.urlparse(url)

    def get_scheme(self):
        return self.parsed_url.scheme

    def get_host(self):
        return self.parsed_url.netloc

    def get_path(self):
        return self.parsed_url.path

    def get_query_params(self):
        return urllib.parse.parse_qs(self.parsed_url.query)

    def get_fragment(self):
        return self.parsed_url.fragment