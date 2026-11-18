class URLHandler:
    def __init__(self, url):
        self.url = url

    def get_scheme(self):
        import urllib.parse
        parsed_url = urllib.parse.urlparse(self.url)
        return parsed_url.scheme

    def get_host(self):
        import urllib.parse
        parsed_url = urllib.parse.urlparse(self.url)
        return parsed_url.hostname

    def get_path(self):
        import urllib.parse
        parsed_url = urllib.parse.urlparse(self.url)
        return parsed_url.path

    def get_query_params(self):
        import urllib.parse
        parsed_url = urllib.parse.urlparse(self.url)
        query_params = urllib.parse.parse_qs(parsed_url.query)
        return dict([(k, v[0]) for k, v in query_params.items()])

    def get_fragment(self):
        import urllib.parse
        parsed_url = urllib.parse.urlparse(self.url)
        return parsed_url.fragment