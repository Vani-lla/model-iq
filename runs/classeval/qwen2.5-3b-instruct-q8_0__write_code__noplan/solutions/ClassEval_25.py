class CookiesUtil:
    def __init__(self, cookies_file):
        self.cookies_file = cookies_file
        self.cookies = None

    def get_cookies(self, response):
        import json
        if 'cookies' in response and isinstance(response['cookies'], dict):
            self.cookies = response['cookies']
            with open(self.cookies_file, 'w') as file:
                json.dump(self.cookies, file)

    def load_cookies(self):
        import json
        try:
            with open(self.cookies_file, 'r') as file:
                self.cookies = json.load(file)
            return self.cookies
        except FileNotFoundError:
            return None

    def _save_cookies(self):
        import json
        try:
            with open(self.cookies_file, 'w') as file:
                json.dump(self.cookies, file)
            return True
        except Exception:
            return False
