class URLHandler:
    def __init__(self, url):
        self.url = url

    def get_scheme(self):
        return self.url.split('://')[0]

    def get_host(self):
        return self.url.split('://')[1].split('/')[0]

    def get_path(self):
        return self.url.split('://')[1].split('/')[1]

    def get_query_params(self):
        query = self.url.split('?')[1]
        params = dict(param.split('=') for param in query.split('&'))
        return params

    def get_fragment(self):
        return self.url.split('#')[1]