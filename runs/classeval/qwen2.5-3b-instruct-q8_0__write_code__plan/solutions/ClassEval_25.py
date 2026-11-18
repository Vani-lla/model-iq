class CookiesUtil:
    def __init__(self, cookies_file):
        self.cookies_file = cookies_file
        self.cookies = None

    def load_cookies(self):
        with open(self.cookies_file, 'r') as file:
            self.cookies = json.load(file)
        return self.cookies

    def get_cookies(self, response):
        cookies = response.cookies
        with open(self.cookies_file, 'w') as file:
            json.dump(cookies, file)
        self.cookies = cookies
        return self.cookies

    def _save_cookies(self):
        with open(self.cookies_file, 'w') as file:
            json.dump(self.cookies, file)
        return True