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
        params = self.url.split('?')[1].split('&')
        query_params = {}
        for param in params:
            key, value = param.split('=')
            query_params[key] = value
        return query_params

    def get_fragment(self):
        return self.url.split('#')[1]